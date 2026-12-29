Name: nim-chronicles
Version: 0.12.4
Release: alt1

Summary: A crafty implementation of structured logging for Nim

License: Apache-2.0
Group: Development/Other
URL: https://github.com/status-im/nim-chronicles

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit 45c823b8af409f82fa35fd5e1f6a7c9a06fe3137
# Source-url: https://github.com/status-im/nim-chronicles/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_chronicles_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: nim-results
BuildRequires: nim-unittest2
BuildRequires: nim-stew
BuildRequires: nim-faststreams
BuildRequires: nim-serialization
BuildRequires: nim-json-serialization
BuildRequires: nim-testutils

%description
A crafty implementation of structured logging for Nim

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a chronicles.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a chronicles %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/chronicles.nim %buildroot%_datadir/nimble/chronicles.nim
ln -s %_target_libdir_noarch/nim/lib/chronicles %buildroot%_datadir/nimble/chronicles

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/chronicles.nim
%_target_libdir_noarch/nim/lib/chronicles/

%dir %_datadir/nimble
%_datadir/nimble/chronicles.nim
%_datadir/nimble/chronicles

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.12.4-alt1
- initial build for ALT Sisyphus.

