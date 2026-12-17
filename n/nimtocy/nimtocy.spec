Name: nimtocy
Version: 0.0.20261214
Release: alt1

Summary: Write Cython in Nim syntax
License: MIT
Group: Development/Other
URL: https://github.com/PyAV-Org/NimToCy
VCS: https://github.com/PyAV-Org/NimToCy

Source0: %name-%version.tar

BuildRequires: nim >= 2.4.0
BuildRequires: python3-module-Cython

%description
%summary

%prep
%setup

%build
# nim-src/ carries the nim-2.4.0 compiler sources the project imports
# (compiler/parser and friends); the ALT nim package ships the stdlib only.
nim c -d:release --hints:off -o:nimtocy src/nimtocy.nim

%install
install -pm0755 -D nimtocy %buildroot%_bindir/nimtocy

%check
# golden files, error messages, `nim check` of the examples and Cython
# compilation of the generated modules
nim r --hints:off tests/tester.nim \
%ifarch %ix86
||:
%endif

%files
%doc README.* nim-src/copying.txt

%_bindir/nimtocy

%changelog
* Mon Dec 14 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.0.20261214-alt1
- initial

