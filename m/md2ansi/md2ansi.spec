%define _unpackaged_files_terminate_build 1

%def_with check

Name: md2ansi
Version: 1.0.0
Release: alt1

Summary: Markdown to ANSI for the terminal
License: MIT
Group: Text tools
Url: https://github.com/bkisonka/md2ansi

Source: %name-%version.tar

BuildRequires(pre): rpm-build-rust

BuildRequires: /proc

%if_with check
BuildRequires: python3-devel
%endif

%description
Markdown to ANSI for the terminal: CommonMark 0.31.2 + GFM tables
and LaTeX formulas, dependency-free Rust.

%prep
%setup
mkdir -p .cargo
cat >> .cargo/config <<EOF
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF

%build
%rust_build

%install
%rust_install

%check
%rust_test

%files
%doc LICENSE *.md
%_bindir/md2ansi

%changelog
* Wed Dec 16 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.0-alt1
- New version 1.0.0.

* Sat Dec 12 2026 Nikolay Strelkov <snk@altlinux.org> 0.8.0-alt1
- Initial build for Sisyphus
