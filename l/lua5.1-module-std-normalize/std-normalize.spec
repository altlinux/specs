%define _unpackaged_files_terminate_build 1

%define oname std.normalize
%define rockspecrev 1
%define oversion %version-%rockspecrev
%global luaver 5.1

Name: lua%luaver-module-std-normalize
Version: 5.1
Release: alt1.%rockspecrev

Summary: Normalized Lua Functions
License: MIT
Group: Development/Other
Url: https://github.com/lua-stdlib/normalize
Vcs: https://github.com/lua-stdlib/normalize
BuildArch: noarch

Source0: %name-%version.tar
Patch: %name-%version-alt.patch

BuildRequires(pre): rpm-macros-lua
BuildRequires: rpm-build-lua
BuildRequires: lua%luaver-luarocks
BuildRequires: lua%luaver-module-luarocks-build-luke

%description
This module can inject deterministic versions of core Lua functions that
do not behave identically across all supported Lua implementations into
your module's lexical environment. Each function is as thin and fast a
version as is possible in each Lua implementation, evaluating to the Lua
C implementation with no overhead when semantics allow.

%prep
%setup
%autopatch -p1

%build
luarocks-%luaver make --verbose --local --deps-mode all --pack-binary-rock \
	%oname-%oversion.rockspec

%install
luarocks-%luaver install --verbose --local --deps-mode none \
	--no-manifest --tree %buildroot%prefix %oname-%oversion.all.rock
%luarocks_move_docs doc
# The macro symlinks the rock doc dir to %_docdir/lua%luaver-module-%oname-%version,
# but the package doc dir follows %name (std-normalize); repoint the symlink
# so it resolves inside the package and the auto file-require is self-provided.
ln -sfn %_docdir/%name-%version %buildroot%luarocks_dbdir/%oname/%oversion/doc

%files
%doc LICENSE.md README.md docs_from_rockstree/*
%lua_modulesdir_noarch/std
%luarocks_dbdir/%oname

%changelog
* Fri Dec 18 2026 Alexandr Shashkin <dutyrok@altlinux.org> 5.1-alt1.1
- Initial build for ALT Sisyphus.
