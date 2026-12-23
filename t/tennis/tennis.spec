%define _unpackaged_files_terminate_build 1
%def_with check

Name: tennis
Version: 0.8.1
Release: alt1
Summary: stylish CSV tables in your terminal

License: MIT
Group: File tools
URL: https://github.com/gurgeous/tennis
VCS: https://github.com/gurgeous/tennis

Source: %name-%version.tar
Source1: vendor.tar

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust

%if_with check
BuildRequires: sqlite3
%endif

%description
tennis is a small CLI for printing stylish CSV tables in your
terminal. Rows will be truncated to fit, and it will automatically
pick nice colors to match your terminal.

%prep
%setup -a1
%rust_prep

%build
%rust_build

%install
%rust_install

%check
export RUST_BACKTRACE=1
%rust_test

%files
%_bindir/%name

%changelog
* Tue Dec 08 2026 Vladislav Eliseev <general@altlinux.org> 0.8.1-alt1
- Initial build for ALT.
