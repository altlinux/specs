%define _unpackaged_files_terminate_build 1
%def_with check

Name: git-cinnabar
Version: 0.7.5
Release: alt1

Summary: Git remote helper for Mercurial repositories
License: MPL-2.0 AND GPL-2.0-only
Group: Development/Tools
Url: https://github.com/glandium/git-cinnabar
VCS: https://github.com/glandium/git-cinnabar.git

Source: %name-%version.tar
Source1: %name-%version-git-core.tar
Source2: %name-%version-git-core-sha1collisiondetection.tar
Source3: vendor.tar

Requires: git-core

BuildRequires(pre): rpm-build-rust
BuildRequires: /proc
BuildRequires: bzlib-devel
BuildRequires: libcurl-devel
BuildRequires: libzstd-devel
BuildRequires: zlib-devel

%if_with check
BuildRequires: git-core
%endif

%description
Git-cinnabar lets Git clone, fetch from and push to Mercurial repositories
without keeping a separate local Mercurial clone.

%prep
%setup -a1 -a2 -a3
%rust_prep

%build
export ZSTD_SYS_USE_PKG_CONFIG=1
%rust_build --locked --no-default-features

%install
%rust_install
ln -s git-cinnabar %buildroot%_bindir/git-remote-hg

%check
export ZSTD_SYS_USE_PKG_CONFIG=1
%rust_test --locked --no-default-features
version=$(%buildroot%_bindir/git-cinnabar --version)
test "$version" = "git-cinnabar %version"

%files
%doc README.md git-core/sha1collisiondetection/LICENSE.txt
%_bindir/git-cinnabar
%_bindir/git-remote-hg

%changelog
* Fri Dec 18 2026 Ajrat Makhmutov <rauty@altlinux.org> 0.7.5-alt1
- Initial build for Sisyphus.
