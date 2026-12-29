Name: nim-ffi
Version: 0.3.0
Release: alt2

Summary: FFI framework with custom header generation

License: MIT OR Apache-2.0
Group: Development/Other
URL: https://github.com/logos-messaging/nim-ffi

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit d98f77141de9c95c0c543d191a79aee18e7536a4
# Source-url: https://github.com/logos-messaging/nim-ffi/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_ffi_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: pkgconfig(bearssl)
BuildRequires: nim-unittest2
BuildRequires: nim-bearssl
BuildRequires: nim-results
BuildRequires: nim-stew
BuildRequires: nim-httputils
BuildRequires: nim-faststreams
BuildRequires: nim-serialization
BuildRequires: nim-json-serialization
BuildRequires: nim-testutils
BuildRequires: nim-chronos
BuildRequires: nim-chronicles
BuildRequires: nim-cbor-serialization

%description
FFI framework with custom header generation

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a ffi.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a ffi %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/ffi.nim %buildroot%_datadir/nimble/ffi.nim
ln -s %_target_libdir_noarch/nim/lib/ffi %buildroot%_datadir/nimble/ffi

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHE LICENSE-MIT
%_target_libdir_noarch/nim/lib/ffi.nim
%_target_libdir_noarch/nim/lib/ffi/

%dir %_datadir/nimble
%_datadir/nimble/ffi.nim
%_datadir/nimble/ffi


%changelog
* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 0.3.0-alt2
- new version 0.3.0
- use system BearSSL; drop BuildRequires: bearssl-source.
- add BuildRequires: pkgconfig(bearssl).

* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.3.0-alt1
- initial build for ALT Sisyphus.
