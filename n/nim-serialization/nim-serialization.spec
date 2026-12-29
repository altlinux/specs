Name: nim-serialization
Version: 0.5.4
Release: alt1

Summary: A modern and extensible serialization framework for Nim

License: Apache-2.0
Group: Development/Other
URL: https://github.com/status-im/nim-serialization

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit b5473564e80a4908cf6c5a038e4c4a6ca7de2223
# Source-url: https://github.com/status-im/nim-serialization/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_serialization_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: nim-results
BuildRequires: nim-faststreams
BuildRequires: nim-stew
BuildRequires: nim-unittest2

%description
A modern and extensible serialization framework for Nim

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a serialization.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a serialization %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/serialization.nim %buildroot%_datadir/nimble/serialization.nim
ln -s %_target_libdir_noarch/nim/lib/serialization %buildroot%_datadir/nimble/serialization

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/serialization.nim
%_target_libdir_noarch/nim/lib/serialization/

%dir %_datadir/nimble
%_datadir/nimble/serialization.nim
%_datadir/nimble/serialization

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.5.4-alt1
- initial build for ALT Sisyphus.

