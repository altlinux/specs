Name: perl-Crypt-RSA
# Crypt::RSA module version and the separate CPAN distribution version.
Version: 1.99
Release: alt3
%define bigint_version 0.06
Summary: RSA cryptosystem using Math::BigInt

License: GPL-1.0-or-later OR Artistic-1.0
Group: Development/Perl
# Source-url: https://cpan.metacpan.org/authors/id/D/DA/DANAJ/Alt-Crypt-RSA-BigInt-%bigint_version.tar.gz
Source: %name-%version.tar
Patch0: alt-crypt-rsa-bigint-load.patch
URL: https://github.com/danaj/Alt-Crypt-RSA-BigInt
BuildArch: noarch
BuildRequires: perl-devel
BuildRequires: perl-Class-Loader
BuildRequires: perl-Convert-ASCII-Armour
BuildRequires: perl-Crypt-Blowfish
BuildRequires: perl-Crypt-CBC
BuildRequires: perl-Data-Buffer
BuildRequires: perl-Digest-MD2
BuildRequires: perl-Digest-SHA
BuildRequires: perl-Math-BigInt
BuildRequires: perl-Math-Prime-Util
BuildRequires: perl-Sort-Versions
BuildRequires: perl-Tie-EncryptedHash

%description
An RSA public-key cryptosystem using Math::BigInt. It provides the
Alt::Crypt::RSA::BigInt API and a compatible Crypt::RSA API.

%prep
%setup
%patch0 -p1

%build
%perl_vendor_build

%install
%perl_vendor_install

%files
%doc Changes Changes.old README LICENSE
%perl_vendor_privlib/Alt
%perl_vendor_privlib/Crypt

%changelog
* Fri Dec 18 2026 Vitaly Lipatov <lav@altlinux.ru> 1.99-alt3
- switch to Alt-Crypt-RSA-BigInt 0.06, retaining the Crypt::RSA API.
- fix loading of Alt::Crypt::RSA::BigInt.
- replace perl-Crypt-Primes and perl-Digest-SHA1 build dependencies with
  perl-Math-BigInt, perl-Math-Prime-Util and perl-Digest-SHA.
- add perl-Class-Loader and perl-Crypt-CBC to build dependencies.

* Tue Jul 06 2021 Igor Vlasenko <viy@altlinux.org> 1.99-alt2
- fixed build (closes: #40378)

* Fri Nov 11 2011 Alexey Tourbin <at@altlinux.ru> 1.99-alt1
- 1.96 -> 1.99

* Mon Nov 22 2010 Igor Vlasenko <viy@altlinux.ru> 1.96-alt1.1
- repair after perl 5.12 upgrade using girar-nmu

* Tue Jul 13 2010 Igor Vlasenko <viy@altlinux.ru> 1.96-alt1
- automated CPAN update

* Sat Sep 06 2008 Vitaly Lipatov <lav@altlinux.ru> 1.58-alt2
- fix directory ownership violation

* Tue Jun 17 2008 Vitaly Lipatov <lav@altlinux.ru> 1.58-alt1
- new version 1.58 (with rpmrb script)

* Sat Aug 27 2005 Vitaly Lipatov <lav@altlinux.ru> 1.56-alt1
- first build for ALT Linux Sisyphus
