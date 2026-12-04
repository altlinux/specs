%define _unpackaged_files_terminate_build 1
%def_with check

Name: flowlens
Version: 0.7.3
Release: alt1

Summary: Command-line network traffic analyzer
License: GPL-3.0-only
Group: Monitoring

URL: https://github.com/power4j/flowlens
VCS: https://github.com/power4j/flowlens

Source: %name-%version.tar
Source1: vendor.tar

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust
BuildRequires: libpcap-devel

%if_with check
BuildRequires: /proc
%endif

ExcludeArch: i586

%description
FlowLens is a command-line network traffic analyzer for
resource-constrained Linux and Windows hosts. It shows
interface traffic and provides best-effort process, IP, and 
outbound-domain attribution.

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
%doc LICENSE README.md
%_bindir/%name

%changelog
* Sat Oct 03 2026 Vladislav Eliseev <general@altlinux.org> 0.7.3-alt1
- Initial build for ALT.
