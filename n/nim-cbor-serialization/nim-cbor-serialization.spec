Name: nim-cbor-serialization
Version: 0.3.0
Release: alt1

Summary: Flexible CBOR serialization not relying on run-time type information

License: Apache-2.0
Group: Development/Other
URL: https://github.com/vacp2p/nim-cbor-serialization

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit 1664160e04d153573373afddc552b9cbf6fbe4dc
# Source-url: https://github.com/vacp2p/nim-cbor-serialization/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_cbor_serialization_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: nim-unittest2
BuildRequires: nim-faststreams
BuildRequires: nim-serialization
BuildRequires: nim-stew
BuildRequires: nim-results

%description
Flexible CBOR serialization not relying on run-time type information

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a cbor_serialization.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a cbor_serialization %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/cbor_serialization.nim %buildroot%_datadir/nimble/cbor_serialization.nim
ln -s %_target_libdir_noarch/nim/lib/cbor_serialization %buildroot%_datadir/nimble/cbor_serialization

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/cbor_serialization.nim
%_target_libdir_noarch/nim/lib/cbor_serialization/

%dir %_datadir/nimble
%_datadir/nimble/cbor_serialization.nim
%_datadir/nimble/cbor_serialization

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.3.0-alt1
- initial build for ALT Sisyphus.

