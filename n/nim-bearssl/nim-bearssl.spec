Name: nim-bearssl
Version: 0.3.1
Release: alt1

Summary: BearSSL wrapper

License: MIT OR Apache-2.0
Group: Development/Other
URL: https://github.com/status-im/nim-bearssl

# Source-url: https://github.com/status-im/nim-bearssl/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: nim_bearssl_smoke.nim
Source2: bearssl_system_probe.nim
Source3: bearssl_system_special.nim
Patch1: nim-bearssl-system.patch

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: binutils
BuildRequires: nim-unittest2
BuildRequires: pkgconfig
BuildRequires: pkgconfig(bearssl)
BuildRequires: libbrssl-tools-devel
Requires: libbearssl-devel
Requires: libbrssl-tools-devel
Requires: pkgconfig

%description
BearSSL wrapper

%prep
%setup
%patch1 -p1
rm -rf bearssl/csources bearssl/csources.patch bearssl/abi/csources_patch.nims

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a bearssl.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a bearssl %buildroot%_target_libdir_noarch/nim/lib/
find %buildroot%_target_libdir_noarch/nim/lib/bearssl/abi -type f -name '*.c' -delete

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/bearssl.nim %buildroot%_datadir/nimble/bearssl.nim
ln -s %_target_libdir_noarch/nim/lib/bearssl %buildroot%_datadir/nimble/bearssl

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/probe-cache --out:build/probe %SOURCE2
readelf -d build/probe | grep '(NEEDED).*\[libbearssl.so.0\]'
test "$(build/probe)" = ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/special-cache --out:build/special -r %SOURCE3
for test_file in tests/test_*.nim; do
    test_name=${test_file##*/}
    nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
        --nimcache:build/${test_name}.cache --out:build/${test_name%%.nim} -r "$test_file"
done

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/bearssl.nim
%_target_libdir_noarch/nim/lib/bearssl/

%dir %_datadir/nimble
%_datadir/nimble/bearssl.nim
%_datadir/nimble/bearssl


%changelog
* Thu Dec 31 2026 Vitaly Lipatov <lav@altlinux.ru> 0.3.1-alt1
- new version 0.3.1
- refresh the system BearSSL patch for the new bindings.

* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.13-alt2
- new version 0.2.13
- use system BearSSL; drop BuildRequires: bearssl-source.
- add BuildRequires: binutils, libbrssl-tools-devel, pkgconfig,
  + pkgconfig(bearssl).

* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.13-alt1
- initial build for ALT Sisyphus.
