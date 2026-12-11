%define _unpackaged_files_terminate_build 1
%def_with check

Name: searchfox-cli
Version: 0.21.3
Release: alt1

Summary: Command-line client for Searchfox
License: MIT OR Apache-2.0
Group: Development/Other
Url: https://github.com/mozilla/searchfox-cli
VCS: https://github.com/mozilla/searchfox-cli.git

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar.xz

BuildRequires(pre): rpm-build-rust
BuildRequires: libsqlite3-devel

%description
Search Mozilla source code from the terminal. Searchfox CLI can find
text and identifiers, show definitions and source lines, and inspect
call graphs, C++ field layouts, and SpiderMonkey GC hazards.

%prep
%setup -q -a 1
%rust_prep

%build
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
%rust_build --locked -p searchfox-cli

%install
%rust_install searchfox-cli

%check
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
export MOZTOOLS_UPDATE_CHECK=0
%rust_test --locked -p searchfox-cli -p searchfox-lib --lib --bins --test help
# The other tests in this target query the public Searchfox service.
%rust_test --locked -p searchfox-lib \
    --test integration -- build_query url_repo_remaps_mozilla_central

%files
%doc LICENSE LICENSE-APACHE LICENSE-MIT README.md
%_bindir/searchfox-cli

%changelog
* Fri Dec 11 2026 Ajrat Makhmutov <rauty@altlinux.org> 0.21.3-alt1
- Package searchfox-cli for ALT.
