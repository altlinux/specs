Name: nim-stint
Version: 0.9.0
Release: alt1

Summary: Efficient stack-based multiprecision int in Nim

License: Apache-2.0 OR MIT
Group: Development/Other
URL: https://github.com/status-im/nim-stint

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit 273fcdfa8dce4ceb975b383ffafe5e79e82766e2
# Source-url: https://github.com/status-im/nim-stint/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_stint_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: nim-results
BuildRequires: nim-stew
BuildRequires: nim-intops
BuildRequires: nim-unittest2

%description
Efficient stack-based multiprecision int in Nim

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a stint.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a stint %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/stint.nim %buildroot%_datadir/nimble/stint.nim
ln -s %_target_libdir_noarch/nim/lib/stint %buildroot%_datadir/nimble/stint

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/stint.nim
%_target_libdir_noarch/nim/lib/stint/

%dir %_datadir/nimble
%_datadir/nimble/stint.nim
%_datadir/nimble/stint

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.9.0-alt1
- initial build for ALT Sisyphus.

