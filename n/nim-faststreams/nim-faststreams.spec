Name: nim-faststreams
Version: 0.5.2
Release: alt1

Summary: Nearly zero-overhead input/output streams for Nim

License: Apache-2.0
Group: Development/Other
URL: https://github.com/status-im/nim-faststreams

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit 059bc2f52546ac14b583639c33372c14b1d46fa3
# Source-url: https://github.com/status-im/nim-faststreams/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_faststreams_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc
BuildRequires: nim-results
BuildRequires: nim-stew
BuildRequires: nim-unittest2

%description
Nearly zero-overhead input/output streams for Nim

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a faststreams.nim %buildroot%_target_libdir_noarch/nim/lib/
cp -a faststreams %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/faststreams.nim %buildroot%_datadir/nimble/faststreams.nim
ln -s %_target_libdir_noarch/nim/lib/faststreams %buildroot%_datadir/nimble/faststreams

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/faststreams.nim
%_target_libdir_noarch/nim/lib/faststreams/

%dir %_datadir/nimble
%_datadir/nimble/faststreams.nim
%_datadir/nimble/faststreams

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.5.2-alt1
- initial build for ALT Sisyphus.

