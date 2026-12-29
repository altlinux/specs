Name: nim-httputils
Version: 0.5.1
Release: alt1

Summary: HTTP request/response helpers & parsing procedures

License: Apache-2.0
Group: Development/Other
URL: https://github.com/status-im/nim-http-utils

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit 7d771ca337bd3bf563f6834569d2a06085ac21f1
# Source-url: https://github.com/status-im/nim-http-utils/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_httputils_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: nim-results
BuildRequires: nim-stew
BuildRequires: nim-unittest2

%description
HTTP request/response helpers & parsing procedures

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a httputils.nim %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/httputils.nim %buildroot%_datadir/nimble/httputils.nim

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE
%_target_libdir_noarch/nim/lib/httputils.nim

%dir %_datadir/nimble
%_datadir/nimble/httputils.nim

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.5.1-alt1
- initial build for ALT Sisyphus.

