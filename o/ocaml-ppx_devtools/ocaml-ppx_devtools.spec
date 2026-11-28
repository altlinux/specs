Name: ocaml-ppx_devtools
Version: 0.1
Release: alt1
Summary: Lightweight inline expect tests, with conditional snapshots
Group: Development/ML
License: LGPL-2.1-or-later WITH OCaml-LGPL-linking-exception
Url: https://github.com/ocsigen/ppx_devtools
VCS: https://github.com/ocsigen/ppx_devtools
Source0: %name-%version.tar

BuildRequires: ocaml >= 4.13
BuildRequires: dune >= 3.20
BuildRequires: ocaml-odoc-devel
BuildRequires: ocaml-out-channel-redirect-devel
BuildRequires: ocaml-ppxlib-devel >= 0.33

%description
ppx_devtools-expect is an inline expect-test ppx in the style of
ppx_expect, with snapshots conditional on runtime axes such as the
backend or the OCaml version. Tests run natively, with js_of_ocaml and
with wasm_of_ocaml.

%package -n ocaml-ppx_devtools-expect
Summary: Lightweight inline expect tests, with conditional snapshots
Group: Development/ML

%description -n ocaml-ppx_devtools-expect
ppx_devtools-expect is an inline expect-test ppx in the style of
ppx_expect, with snapshots conditional on runtime axes such as the
backend or the OCaml version. Tests run natively, with js_of_ocaml and
with wasm_of_ocaml.

%package -n ocaml-ppx_devtools-expect-devel
Summary: Development files for ocaml-ppx_devtools-expect
Requires: ocaml-ppx_devtools-expect = %EVR
Group: Development/ML

%description -n ocaml-ppx_devtools-expect-devel
Development files for ocaml-ppx_devtools-expect.

%package -n ocaml-ppx_devtools-optcomp
Summary: Lightweight ppx for conditional compilation
Group: Development/ML

%description -n ocaml-ppx_devtools-optcomp
ppx_devtools-optcomp gates code at compile time with [@if] attributes,
depending on the OCaml version, the operating system or the compiler
flavour.

%package -n ocaml-ppx_devtools-optcomp-devel
Summary: Development files for ocaml-ppx_devtools-optcomp
Requires: ocaml-ppx_devtools-optcomp = %EVR
Group: Development/ML

%description -n ocaml-ppx_devtools-optcomp-devel
Development files for ocaml-ppx_devtools-optcomp.

%prep
%setup

%build
%dune_build -p ppx_devtools-expect,ppx_devtools-optcomp

%install
%dune_install_multi ppx_devtools-expect ppx_devtools-optcomp

%files -n ocaml-ppx_devtools-expect -f ocaml-files.runtime.ppx_devtools-expect

%files -n ocaml-ppx_devtools-expect-devel -f ocaml-files.devel.ppx_devtools-expect

%files -n ocaml-ppx_devtools-optcomp -f ocaml-files.runtime.ppx_devtools-optcomp

%files -n ocaml-ppx_devtools-optcomp-devel -f ocaml-files.devel.ppx_devtools-optcomp

%changelog
* Sat Nov 28 2026 Anton Farygin <rider@altlinux.org> 0.1-alt1
- Initial build for ALT Linux.
