%define _unpackaged_files_terminate_build 1
%define dist Clone
Name: perl-%dist
Version: 0.53
Release: alt1

Summary: Recursively copy Perl datatypes

License: GPL or Artistic
Group: Development/Perl

URL: %CPAN %dist
Source0: http://www.cpan.org/authors/id/A/AT/ATOOMIC/%{dist}-%{version}.tar.gz

# Automatically added by buildreq on Fri Oct 07 2011
BuildRequires: perl-devel perl(B/COW.pm)

%description
This module provides a clone() method which makes recursive
copies of nested hash, array, scalar and reference types,
including tied variables and objects.

%prep
%setup -n %{dist}-%{version}

%build
%perl_vendor_build

%install
%perl_vendor_install

%files
%doc Changes README.md
%perl_vendor_archlib/Clone*
%perl_vendor_autolib/Clone*

%changelog
* Fri Dec 18 2026 Vitaly Lipatov <lav@altlinux.ru> 0.53-alt1
- new version 0.53
- fixes:
  + CVE-2026-149919: avoid copying unsafe Perl and XS magic.
  + CVE-2026-151076: preserve encoding of shared hash keys.
  + CVE-2026-151077: detach clones from shared array elements.
  + CVE-2026-151078: retain sources while cloning tied data.
  + CVE-2026-151079: handle hash mutation during tied FETCH.
  + CVE-2026-151080: preserve aliases past the recursion limit.
  + CVE-2026-151081: handle cycles through shared hashes.
  + CVE-2026-151082: release partial clones on exceptions.
  + CVE-2026-154483: handle variables untied during cloning.

* Mon Oct 12 2026 Vitaly Lipatov <lav@altlinux.ru> 0.51-alt1
- NMU: new version 0.51.

* Thu Apr 03 2025 Igor Vlasenko <viy@altlinux.org> 0.47-alt1
- automated CPAN update

* Sat Oct 22 2022 Igor Vlasenko <viy@altlinux.org> 0.46-alt1
- automated CPAN update

* Mon Apr 27 2020 Igor Vlasenko <viy@altlinux.ru> 0.45-alt1
- automated CPAN update

* Wed Apr 22 2020 Igor Vlasenko <viy@altlinux.ru> 0.44-alt1
- automated CPAN update

* Wed Jul 31 2019 Igor Vlasenko <viy@altlinux.ru> 0.43-alt1
- automated CPAN update

* Thu Jan 24 2019 Igor Vlasenko <viy@altlinux.ru> 0.41-alt1.1
- rebuild with new perl 5.28.1

* Sun Oct 28 2018 Igor Vlasenko <viy@altlinux.ru> 0.41-alt1
- automated CPAN update

* Wed Oct 24 2018 Igor Vlasenko <viy@altlinux.ru> 0.40-alt1
- automated CPAN update

* Fri Dec 15 2017 Igor Vlasenko <viy@altlinux.ru> 0.39-alt1.1
- rebuild with new perl 5.26.1

* Tue May 09 2017 Igor Vlasenko <viy@altlinux.ru> 0.39-alt1
- automated CPAN update

* Fri Feb 03 2017 Igor Vlasenko <viy@altlinux.ru> 0.38-alt1.1.1
- rebuild with new perl 5.24.1

* Wed Nov 25 2015 Igor Vlasenko <viy@altlinux.ru> 0.38-alt1.1
- rebuild with new perl 5.22.0

* Mon Jan 19 2015 Igor Vlasenko <viy@altlinux.ru> 0.38-alt1
- automated CPAN update

* Tue Dec 09 2014 Igor Vlasenko <viy@altlinux.ru> 0.37-alt1.1
- rebuild with new perl 5.20.1

* Mon May 19 2014 Igor Vlasenko <viy@altlinux.ru> 0.37-alt1
- automated CPAN update

* Tue Dec 10 2013 Igor Vlasenko <viy@altlinux.ru> 0.36-alt1
- automated CPAN update

* Thu Sep 12 2013 Igor Vlasenko <viy@altlinux.ru> 0.35-alt1
- automated CPAN update

* Tue Aug 27 2013 Vladimir Lettiev <crux@altlinux.ru> 0.34-alt2
- built for perl 5.18

* Wed Jul 24 2013 Igor Vlasenko <viy@altlinux.ru> 0.34-alt1
- automated CPAN update

* Tue Aug 28 2012 Vladimir Lettiev <crux@altlinux.ru> 0.31-alt4
- rebuilt for perl-5.16

* Thu Oct 06 2011 Alexey Tourbin <at@altlinux.ru> 0.31-alt3
- rebuilt for perl-5.14

* Tue Oct 04 2011 Alexey Tourbin <at@altlinux.ru> 0.31-alt2
- rebuilt as plain src.rpm

* Mon Sep 20 2010 Alexey Tourbin <at@altlinux.ru> 0.31-alt1.1
- rebuilt for perl-5.12

* Tue Mar 10 2009 Alexey Tourbin <at@altlinux.ru> 0.31-alt1
- 0.28 -> 0.31

* Wed Mar 05 2008 Alexey Tourbin <at@altlinux.ru> 0.28-alt1
- 0.27 -> 0.28

* Thu Jul 26 2007 Alexey Tourbin <at@altlinux.ru> 0.27-alt1
- 0.22 -> 0.27
- Clone.pm: replaced DynaLoader with XSLoader, removed AutoLoader

* Tue Feb 27 2007 Alexey Tourbin <at@altlinux.ru> 0.22-alt1
- 0.20 -> 0.22

* Thu Jul 06 2006 Alexey Tourbin <at@altlinux.ru> 0.20-alt1
- 0.18 -> 0.20

* Tue Sep 06 2005 Alexey Tourbin <at@altlinux.ru> 0.18-alt1
- initial revision (for PPI) (also for Class::DBI)
