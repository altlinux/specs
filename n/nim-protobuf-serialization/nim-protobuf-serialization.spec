Name: nim-protobuf-serialization
Version: 0.6.2
Release: alt1

Summary: Protobuf implementation compatible with the nim-serialization framework.

License: MIT
Group: Development/Other
URL: https://github.com/status-im/nim-protobuf-serialization

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit a671c6d497c7028ed7390b2d5a80c7b62138c586
# Source-url: https://github.com/status-im/nim-protobuf-serialization/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_protobuf_serialization_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: nim-results
BuildRequires: nim-faststreams
BuildRequires: nim-npeg
BuildRequires: nim-serialization
BuildRequires: nim-stew
BuildRequires: nim-unittest2

%description
Protobuf implementation compatible with the nim-serialization framework.

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a protobuf_serialization.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a protobuf_serialization %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/protobuf_serialization.nim %buildroot%_datadir/nimble/protobuf_serialization.nim
ln -s %_target_libdir_noarch/nim/lib/protobuf_serialization %buildroot%_datadir/nimble/protobuf_serialization

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/protobuf_serialization.nim
%_target_libdir_noarch/nim/lib/protobuf_serialization/

%dir %_datadir/nimble
%_datadir/nimble/protobuf_serialization.nim
%_datadir/nimble/protobuf_serialization

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.6.2-alt1
- initial build for ALT Sisyphus.

