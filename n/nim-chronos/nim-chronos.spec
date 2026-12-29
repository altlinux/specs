Name: nim-chronos
Version: 4.4.0
Release: alt2

Summary: Networking framework with async/await support

License: MIT OR Apache-2.0
Group: Development/Other
URL: https://github.com/status-im/nim-chronos

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit 0de7b335d0ad5557ad5ba71a4b7662f7b201750e
# Source-url: https://github.com/status-im/nim-chronos/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_chronos_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: pkgconfig(bearssl)
BuildRequires: nim-bearssl
BuildRequires: nim-httputils
BuildRequires: nim-results
BuildRequires: nim-stew
BuildRequires: nim-unittest2

%description
Networking framework with async/await support

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a chronos.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a chronos %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/chronos.nim %buildroot%_datadir/nimble/chronos.nim
ln -s %_target_libdir_noarch/nim/lib/chronos %buildroot%_datadir/nimble/chronos

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/chronos.nim
%_target_libdir_noarch/nim/lib/chronos/

%dir %_datadir/nimble
%_datadir/nimble/chronos.nim
%_datadir/nimble/chronos


%changelog
* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 4.4.0-alt2
- new version 4.4.0
- use system BearSSL; drop BuildRequires: bearssl-source.
- add BuildRequires: pkgconfig(bearssl).

* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 4.4.0-alt1
- initial build for ALT Sisyphus.
