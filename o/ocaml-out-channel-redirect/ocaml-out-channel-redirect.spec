# Missing test dependencies in Sisyphus:
#   - ocaml-js-of-ocaml-devel
%def_without check
Name: ocaml-out-channel-redirect
Version: 0.2
Release: alt1
Summary: Redirect and capture output written to out_channels
Group: Development/ML
License: MIT
Url: https://github.com/hhugo/out-channel-redirect
VCS: https://github.com/hhugo/out-channel-redirect
Source0: %name-%version.tar

BuildRequires: ocaml >= 4.11
BuildRequires: dune >= 3.17
BuildRequires: ocaml-ocamlformat-devel
BuildRequires: ocaml-odoc-devel

%if_with check
# Missing test dependencies in Sisyphus:
#BuildRequires: ocaml-js-of-ocaml-devel
BuildRequires: ocaml-js-of-ocaml-devel
%endif

%description
An OCaml library for redirecting and capturing output written to
out_channels, with support for native, JavaScript (js_of_ocaml), and
WebAssembly (wasm_of_ocaml) targets.

%package devel
Summary: Development files for %name
Requires: %name = %EVR
Group: Development/ML

%description devel
The %name-devel package contains libraries and signature files for
developing applications that use %name.

%prep
%setup

%build
%dune_build -p out-channel-redirect

%install
%dune_install out-channel-redirect

%check
%dune_check -p out-channel-redirect

%files -f ocaml-files.runtime
%doc README.md

%files devel -f ocaml-files.devel

%changelog
* Sat Nov 28 2026 Anton Farygin <rider@altlinux.org> 0.2-alt1
- Initial build for ALT Linux.
