// ABOUTME: Live DNS tests for the authoritative check against real registry nameservers.
// ABOUTME: Covers zones with no NS records of their own, which delegate from a parent zone.

use std::time::Duration;

use vacant::{DnsClient, DnsVerdict};

fn dns() -> DnsClient {
    DnsClient::new(Duration::from_secs(4)).expect("dns client init")
}

// qc.ca and fi.it have no NS records: CIRA's and nic.it's servers delegate
// the names under them directly from ca and it.

#[test]
fn registered_name_under_a_zone_without_ns_is_registered() {
    match dns().check_authoritative("fi.it", "comune.fi.it") {
        DnsVerdict::Registered { detail } => {
            assert!(
                detail.contains("zone it"),
                "detail names the zone: {detail}"
            )
        }
        other => panic!("expected Registered, got {other:?}"),
    }
}

#[test]
fn unregistered_name_under_a_zone_without_ns_is_not_a_failure() {
    match dns().check_authoritative("qc.ca", "zq7-vacant-test-unregistered.qc.ca") {
        DnsVerdict::Available { detail } | DnsVerdict::Nodata { detail } => {
            assert!(
                detail.contains("zone ca"),
                "detail names the zone: {detail}"
            )
        }
        other => panic!("expected Available or Nodata, got {other:?}"),
    }
}

#[test]
fn zone_with_its_own_ns_keeps_its_detail() {
    match dns().check_authoritative("co.uk", "google.co.uk") {
        DnsVerdict::Registered { detail } => {
            assert!(!detail.contains("zone"), "no fallback note: {detail}")
        }
        other => panic!("expected Registered, got {other:?}"),
    }
}
