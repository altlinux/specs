Name: nim-stew
Version: 0.5.2
Release: alt1

Summary: Backports, standard library candidates and small utilities that don't yet deserve their own repository

License: MIT OR Apache-2.0
Group: Development/Other
URL: https://github.com/status-im/nim-stew

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit c75502ceedb5ed2a37b7b5e4744fc71313682859
# Source-url: https://github.com/status-im/nim-stew/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_stew_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: nim-results
BuildRequires: nim-unittest2

%description
Backports, standard library candidates and small utilities that don't yet deserve their own repository

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a stew %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/stew %buildroot%_datadir/nimble/stew

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/stew/

%dir %_datadir/nimble
%_datadir/nimble/stew

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.5.2-alt1
- initial build for ALT Sisyphus.

