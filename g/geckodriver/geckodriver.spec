%define _unpackaged_files_terminate_build 1

Name: geckodriver
Version: 0.37.1
Release: alt1

Summary: WebDriver proxy for Firefox and other Gecko-based browsers
License: MPL-2.0
Group: Development/Tools
Url: https://firefox-source-docs.mozilla.org/testing/geckodriver
VCS: https://github.com/mozilla/geckodriver.git

Source: %name-%version.tar
Source1: %name-%version-vendor.tar

BuildRequires(pre): rpm-build-rust

%description
geckodriver lets WebDriver clients automate Firefox and other Gecko-based
browsers. It translates HTTP requests from the W3C WebDriver protocol
into commands for Mozilla's Marionette remote control protocol.

%prep
%setup -a1
%rust_prep

%build
%rust_build

%install
%rust_install

%check
%rust_test

%files
%doc README.md CHANGES.md LICENSE
%_bindir/geckodriver

%changelog
* Mon Dec 21 2026 Grant Makyan <karonus@altlinux.org> 0.37.1-alt1
- Initial build for ALT.
