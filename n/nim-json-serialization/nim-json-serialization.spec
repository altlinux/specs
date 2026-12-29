Name: nim-json-serialization
Version: 0.4.5
Release: alt1

Summary: Flexible JSON serialization not relying on run-time type information

License: Apache-2.0
Group: Development/Other
URL: https://github.com/status-im/nim-json-serialization

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit 73c37b46591cf3d6a19d39ff0ed14b2e77433778
# Source-url: https://github.com/status-im/nim-json-serialization/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_json_serialization_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: nim-unittest2
BuildRequires: nim-faststreams
BuildRequires: nim-results
BuildRequires: nim-serialization
BuildRequires: nim-stew

%description
Flexible JSON serialization not relying on run-time type information

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a json_serialization.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a json_serialization %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/json_serialization.nim %buildroot%_datadir/nimble/json_serialization.nim
ln -s %_target_libdir_noarch/nim/lib/json_serialization %buildroot%_datadir/nimble/json_serialization

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/json_serialization.nim
%_target_libdir_noarch/nim/lib/json_serialization/

%dir %_datadir/nimble
%_datadir/nimble/json_serialization.nim
%_datadir/nimble/json_serialization

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.4.5-alt1
- initial build for ALT Sisyphus.

