// ABOUTME: End-to-end tests for the orchestrator's cache-write contract.
// ABOUTME: Rows are keyed by registrable name, and verdicts that need no network are not stored.

use std::str::FromStr;
use std::time::Duration;

use tempfile::TempDir;
use vacant::{check_many, DiskCache, DnsClient, RuleSet};

const FIXTURE: &str = r#"
[default]
min_length = 1
max_length = 63
charset = "ldh"
no_edge_hyphen = true
no_tagged_hyphen = true

[zone.com]

[zone."co.uk"]
forbidden_labels = ["gov"]
"#;

fn rules() -> RuleSet {
    RuleSet::from_str(FIXTURE).expect("fixture is valid")
}

fn dns() -> DnsClient {
    DnsClient::new(Duration::from_secs(1)).expect("dns client init")
}

#[test]
fn subdomain_uses_the_row_of_its_registrable_name() {
    let tmp = TempDir::new().expect("tempdir");
    let cache = DiskCache::open(&tmp.path().join("results.db")).expect("open cache");
    cache
        .put("alltuner.com", "com", "registered", "delegated")
        .expect("cache put");

    let inputs = vec!["https://www.docs.alltuner.com/x".to_string()];
    let results = check_many(&rules(), &dns(), Some(&cache), &inputs, 86_400, 1, false);
    assert_eq!(results[0].input, inputs[0]);
    assert_eq!(results[0].domain, "alltuner.com");
    assert_eq!(results[0].status.as_str(), "registered");
    assert!(results[0].from_cache);

    let row = cache
        .get("www.docs.alltuner.com", 86_400)
        .expect("cache get");
    assert!(row.is_none());
}

#[test]
fn forbidden_label_overrides_a_stale_available_cache_row() {
    let tmp = TempDir::new().expect("tempdir");
    let cache = DiskCache::open(&tmp.path().join("results.db")).expect("open cache");
    let rs = rules();
    let dc = dns();

    // Seed a row as if gov.co.uk had been confirmed available before the label
    // was added to the policy blocklist.
    cache
        .put("gov.co.uk", "co.uk", "available", "RDAP 404")
        .expect("seed cache");

    // Precheck must win: the deterministic policy verdict overrides the cache,
    // and the result is not served from cache.
    let inputs = vec!["gov.co.uk".to_string()];
    let results = check_many(&rs, &dc, Some(&cache), &inputs, 86_400, 1, false);
    assert_eq!(results[0].status.as_str(), "reserved");
    assert!(!results[0].from_cache);
    assert!(results[0].detail.contains("forbidden-label"));
}

#[test]
fn rdap_cooldown_round_trips_and_expires() {
    let tmp = TempDir::new().expect("tempdir");
    let cache = DiskCache::open(&tmp.path().join("results.db")).expect("open cache");

    cache
        .block_rdap_host("rdap.example.test", 300)
        .expect("block host");
    // An already-elapsed cooldown must not come back as blocked.
    cache
        .block_rdap_host("rdap.expired.test", -10)
        .expect("block host");

    let blocked = cache.blocked_rdap_hosts().expect("read blocked");
    assert!(blocked.contains("rdap.example.test"));
    assert!(!blocked.contains("rdap.expired.test"));
}
