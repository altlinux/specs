Name: nim-unittest2
Version: 0.2.5
Release: alt1

Summary: unittest fork with support for parallel test execution

License: MIT
Group: Development/Other
URL: https://github.com/status-im/nim-unittest2

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit 26f2ef3ae0ec72a2a75bfe557e02e88f6a31c189
# Source-url: https://github.com/status-im/nim-unittest2/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_unittest2_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc

%description
unittest fork with support for parallel test execution

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a unittest2.nim %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/unittest2.nim %buildroot%_datadir/nimble/unittest2.nim

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE.txt
%_target_libdir_noarch/nim/lib/unittest2.nim

%dir %_datadir/nimble
%_datadir/nimble/unittest2.nim

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.5-alt1
- initial build for ALT Sisyphus.

