Name: nim-results
Version: 0.5.1
Release: alt1

Summary: Friendly, exception-free value-or-error returns, similar to Option[T]

License: MIT
Group: Development/Other
URL: https://github.com/arnetheduck/nim-results

# Locked upstream revision from nim-sds 0.4.0 nimble.lock.
%define commit df8113dda4c2d74d460a8fa98252b0b771bf1f27
# Source-url: https://github.com/arnetheduck/nim-results/archive/%commit.tar.gz
Source: %name-%version.tar
Source1: nim_results_smoke.nim

BuildArch: noarch
BuildRequires: nim
BuildRequires: gcc

%description
Friendly, exception-free value-or-error returns, similar to Option[T]

%prep
%setup

%install
install -d %buildroot%_target_libdir_noarch/nim/lib
cp -a results.nim %buildroot%_target_libdir_noarch/nim/lib/

# Expose a third-party search path: pkg/ imports exclude Nim standard-library paths.
install -d %buildroot%_datadir/nimble
ln -s %_target_libdir_noarch/nim/lib/results.nim %buildroot%_datadir/nimble/results.nim

%check
mkdir -p build
nim c --path:%_datadir/nimble --skipUserCfg --skipParentCfg --skipProjCfg --path:. \
    --nimcache:build/nimcache --out:build/smoke -r %SOURCE1

%files
%dir %_target_libdir_noarch/nim
%dir %_target_libdir_noarch/nim/lib
%doc README.md LICENSE-APACHEv2 LICENSE-MIT
%_target_libdir_noarch/nim/lib/results.nim

%dir %_datadir/nimble
%_datadir/nimble/results.nim

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.5.1-alt1
- initial build for ALT Sisyphus.

