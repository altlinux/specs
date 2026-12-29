Name: nim-metrics
Version: 0.2.2
Release: alt2

Summary: Metrics client library supporting Prometheus

License: MIT OR Apache-2.0
Group: Development/Other
URL: https://github.com/status-im/nim-metrics

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit 9f2e1d4a4164deb37603b16cedd1707408ee5955
# Source-url: https://github.com/status-im/nim-metrics/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_metrics_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: pkgconfig(bearssl)
BuildRequires: nim-unittest2
BuildRequires: nim-bearssl
BuildRequires: nim-httputils
BuildRequires: nim-chronos
BuildRequires: nim-results
BuildRequires: nim-stew

%description
Metrics client library supporting Prometheus

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a metrics.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a metrics %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/metrics.nim %buildroot%_datadir/nimble/metrics.nim
ln -s %_target_libdir_noarch/nim/lib/metrics %buildroot%_datadir/nimble/metrics

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/metrics.nim
%_target_libdir_noarch/nim/lib/metrics/

%dir %_datadir/nimble
%_datadir/nimble/metrics.nim
%_datadir/nimble/metrics


%changelog
* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.2-alt2
- new version 0.2.2
- use system BearSSL; drop BuildRequires: bearssl-source.
- add BuildRequires: pkgconfig(bearssl).

* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.2-alt1
- initial build for ALT Sisyphus.
