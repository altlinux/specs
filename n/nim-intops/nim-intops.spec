Name: nim-intops
Version: 1.0.8
Release: alt1

Summary: Core arithmetic operations for CPU-sized integers.

License: MIT OR Apache-2.0
Group: Development/Other
URL: https://github.com/vacp2p/nim-intops

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit ade5d78d60124d1fd50d2109c5eb9416ed147231
# Source-url: https://github.com/vacp2p/nim-intops/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_intops_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: nim-unittest2

%description
Core arithmetic operations for CPU-sized integers.

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a src/intops.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a src/intops %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/intops.nim %buildroot%_datadir/nimble/intops.nim
ln -s %_target_libdir_noarch/nim/lib/intops %buildroot%_datadir/nimble/intops

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:src \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/intops.nim
%_target_libdir_noarch/nim/lib/intops/

%dir %_datadir/nimble
%_datadir/nimble/intops.nim
%_datadir/nimble/intops

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0.8-alt1
- initial build for ALT Sisyphus.

