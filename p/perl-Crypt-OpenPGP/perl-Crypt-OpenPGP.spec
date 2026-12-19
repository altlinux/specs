%define _unpackaged_files_terminate_build 1
BuildRequires: perl-podlators perl(Digest/SHA.pm)
BuildRequires: perl(Bytes/Random/Secure.pm) perl(Alt/Crypt/RSA/BigInt.pm)
%define dist Crypt-OpenPGP
Name: perl-%dist
Version: 1.24
Release: alt1

Summary: Pure-Perl OpenPGP-compatible PGP implementation
License: GPL or Artistic
Group: Development/Perl

URL: %CPAN %dist
Source0: http://www.cpan.org/authors/id/T/TI/TIMLEGGE/%{dist}-%{version}.tar.gz

Patch0: mandatory-prerequisites.patch

BuildArch: noarch

# Automatically added by buildreq on Tue Jan 25 2011
BuildRequires: openssl perl-Crypt-Blowfish perl-Crypt-CAST5_PP perl-Crypt-DES_EDE3 perl(Crypt/DSA/GMP.pm) perl-Crypt-IDEA perl-Crypt-RIPEMD160 perl-Crypt-RSA perl-Crypt-Rijndael perl-Crypt-Twofish perl-File-HomeDir perl-Filter perl-Math-BigInt-GMP perl-libwww perl(Test/Exception.pm) perl(Term/ReadKey.pm)

%description
Crypt::OpenPGP is a pure-Perl implementation of the OpenPGP standard.
In addition to support for the standard itself, Crypt::OpenPGP claims
compatibility with many other PGP implementations, both those that support
the standard and those that preceded it.

%package scripts
Summary: %name scripts
Group: Development/Perl
Requires: %{?epoch:%epoch:}%name = %version-%release

%description scripts
scripts for %name


%prep
%setup -n %{dist}-%{version}
%patch0 -p1

%build
%perl_vendor_build

%install
%perl_vendor_install

%files
%doc Changes README CREDITS
%perl_vendor_privlib/Crypt

%files scripts
%_bindir/*
#_man1dir/*


%changelog
* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 1.24-alt1
- new version 1.24
- fixes:
  + CVE-2026-107442: limit decompression and packet counts.
  + CVE-2026-125429: validate document signature types.
  + CVE-2026-134622: reject short key IDs.
  + CVE-2026-134725: return errors on malformed messages.
  + CVE-2026-134727: require integrity protection by default.
  + CVE-2026-134728: validate subkey binding signatures.
  + CVE-2026-134729: preserve signed trailing whitespace.
  + CVE-2026-134760: verify only the supplied signed data.
  + CVE-2026-134869: return failure for invalid signatures in pgplet.
  + CVE-2026-137701: validate user ID self-certifications.
- require the mandatory random source and BigInt RSA backend.
- added BuildRequires: perl(Bytes/Random/Secure.pm) and
  perl(Alt/Crypt/RSA/BigInt.pm) for mandatory upstream prerequisites.


* Mon Oct 12 2026 Vitaly Lipatov <lav@altlinux.ru> 1.21-alt1
- NMU: new version 1.21 (uses Crypt::DSA::GMP instead of Crypt::DSA).

* Thu Apr 03 2025 Igor Vlasenko <viy@altlinux.org> 1.19-alt1
- automated CPAN update

* Wed Apr 22 2020 Igor Vlasenko <viy@altlinux.ru> 1.12-alt1.1
- dropped deprecated BR: perl-Module-Install

* Sun Oct 11 2015 Igor Vlasenko <viy@altlinux.ru> 1.12-alt1
- automated CPAN update

* Tue Dec 16 2014 Igor Vlasenko <viy@altlinux.ru> 1.08-alt1
- automated CPAN update

* Tue Aug 19 2014 Igor Vlasenko <viy@altlinux.ru> 1.07-alt1
- automated CPAN update

* Wed Dec 18 2013 Vladimir Lettiev <crux@altlinux.ru> 1.06-alt2
- fixed build (RT#81442)

* Tue Jan 25 2011 Alexey Tourbin <at@altlinux.ru> 1.06-alt1
- 1.05 -> 1.06

* Fri Apr 09 2010 Victor Forsiuk <force@altlinux.org> 1.04-alt1
- 1.04

* Sat Sep 06 2008 Vitaly Lipatov <lav@altlinux.ru> 1.03-alt3
- fix directory ownership violation

* Tue Jan 23 2007 Vitaly Lipatov <lav@altlinux.ru> 1.03-alt2
- cleanup spec

* Sat Aug 27 2005 Vitaly Lipatov <lav@altlinux.ru> 1.03-alt1
- first build for ALT Linux Sisyphus
