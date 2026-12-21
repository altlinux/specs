%define _unpackaged_files_terminate_build 1
%define dist Lingua-CU
Name: perl-Lingua-CU
Version: 0.04
Release: alt2

Summary: A Perl module for working with Church Slavonic text

License: GPL-1.0-or-later OR Artistic-1.0-Perl
Group: Development/Perl
URL: https://github.com/typiconman/Perl-Lingua-CU

# Source-url: https://github.com/typiconman/Perl-Lingua-CU/archive/46d9a570e103f22f275d61908eb8519efebaec50.tar.gz
Source: %name-%version.tar

BuildArch: noarch

BuildRequires: perl-Parse-CPAN-Meta perl-Tie-IxHash perl-Unicode-Collate perl-podlators

BuildRequires: perl-devel

%description
A Perl module for working with Church Slavonic text.

%prep
%setup

%build
%perl_vendor_build

%install
%perl_vendor_install

%files
%doc Changes README
%_bindir/hip2unicode
%_bindir/ucs2unicode
%_bindir/unicode2ucs
%_man1dir/*
%dir %perl_vendor_privlib/Lingua/
%perl_vendor_privlib/Lingua/CU/
%perl_vendor_privlib/Lingua/CU.pm
%perl_vendor_privlib/Lingua/mklocale.pl

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 0.04-alt2
- update to git snapshot 46d9a57 (2026-12-18)
- pack unicode2ucs
- fix License tag (same terms as Perl)

* Tue Jun 01 2021 Vitaly Lipatov <lav@altlinux.ru> 0.04-alt1
- initial build for ALT Sisyphus
