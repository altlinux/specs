Name: nim-npeg
Version: 1.3.0
Release: alt1

Summary: a PEG library

License: MIT
Group: Development/Other
URL: https://github.com/zevv/npeg

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit 409f6796d0e880b3f0222c964d1da7de6e450811
# Source-url: https://github.com/zevv/npeg/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_npeg_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc

%description
a PEG library

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a src/npeg.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a src/npeg %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/npeg.nim %buildroot%_datadir/nimble/npeg.nim
ln -s %_target_libdir_noarch/nim/lib/npeg %buildroot%_datadir/nimble/npeg

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:src \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE
%_target_libdir_noarch/nim/lib/npeg.nim
%_target_libdir_noarch/nim/lib/npeg/

%dir %_datadir/nimble
%_datadir/nimble/npeg.nim
%_datadir/nimble/npeg

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 1.3.0-alt1
- initial build for ALT Sisyphus.

