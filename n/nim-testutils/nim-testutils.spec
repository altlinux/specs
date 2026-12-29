Name: nim-testutils
Version: 0.8.3
Release: alt1

Summary: A unittest framework

License: Apache-2.0
Group: Development/Other
URL: https://github.com/status-im/nim-testutils

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit 3feb84e206660d5289caefbe7b0f66f97d9ec084
# Source-url: https://github.com/status-im/nim-testutils/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_testutils_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: nim-results
BuildRequires: nim-stew
BuildRequires: nim-unittest2

%description
A unittest framework

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a testutils.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a testutils %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/testutils.nim %buildroot%_datadir/nimble/testutils.nim
ln -s %_target_libdir_noarch/nim/lib/testutils %buildroot%_datadir/nimble/testutils

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/testutils.nim
%_target_libdir_noarch/nim/lib/testutils/

%dir %_datadir/nimble
%_datadir/nimble/testutils.nim
%_datadir/nimble/testutils

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.8.3-alt1
- initial build for ALT Sisyphus.

