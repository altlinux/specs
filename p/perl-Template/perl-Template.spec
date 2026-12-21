%define _unpackaged_files_terminate_build 1
# altfork: https://bugzilla.altlinux.org/show_bug.cgi?id=38635
%def_without altbugzilla
%define dist Template-Toolkit
Name: perl-Template
Version: 3.107
Release: alt1

Summary: Perl Template Toolkit

License: GPL-1.0-or-later OR Artistic-1.0-Perl
Group: Development/Perl

URL: http://www.template-toolkit.org
Source0: https://cpan.metacpan.org/authors/id/A/AT/ATOOMIC/%{dist}-%{version}.tar.gz
Patch: Template-Toolkit-2.22-alt-no-apache.patch
Patch2: Template-Toolkit-3.008-alt-initialize-variable.patch
Patch4: Template-Toolkit-3.007-alt-encode-utf8.patch

# Automatically added by buildreq on Sun Oct 09 2011
BuildRequires: perl-AppConfig perl-CGI perl-Date-Calc perl-HTML-Parser perl-Image-Info perl-Math-Complex perl-Pod-POM perl-devel perl-podlators perl-unicore

%description
The Template Toolkit is a collection of modules which implement a
fast, flexible, powerful and extensible template processing system.
It was originally designed and remains primarily useful for generating
dynamic web content, but it can be used equally well for processing
any other kind of text based documents: HTML, XML, POD, PostScript,
LaTeX, and so on.

%prep
%setup -n %{dist}-%{version}
%patch -p1
%patch2 -p1
%if_with altbugzilla
%patch4 -p1
%endif

%build
%perl_vendor_build TT_XS_ENABLE=y TT_XS_DEFAULT=y TT_ACCEPT=y \
    INSTALLMAN1DIR=%_man1dir

%install
%perl_vendor_install

%files
%doc	Changes README.md HACKING.md INSTALL.md

	%perl_vendor_archlib/Template.pm
%dir	%perl_vendor_archlib/Template
	%perl_vendor_archlib/Template/*.pm
%doc	%perl_vendor_archlib/Template/*.pod
%dir	%perl_vendor_archlib/Template/Namespace
	%perl_vendor_archlib/Template/Namespace/*.pm
%dir	%perl_vendor_archlib/Template/Plugin
	%perl_vendor_archlib/Template/Plugin/*.pm
%dir	%perl_vendor_archlib/Template/Stash
	%perl_vendor_archlib/Template/Stash/*.pm

%doc	%perl_vendor_archlib/Template/Manual
%doc	%perl_vendor_archlib/Template/Tutorial

%dir	%perl_vendor_archlib/Template/Tools
%doc	%perl_vendor_archlib/Template/Tools/*.pod

%dir	%perl_vendor_autolib/Template
	%perl_vendor_autolib/Template/Stash

	%_bindir/tpage
	%_bindir/ttree
	%_man1dir/tpage.*
	%_man1dir/ttree.*
%dir	%perl_vendor_archlib/Template/App
	%perl_vendor_archlib/Template/App/ttree.pm

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 3.107-alt1
- NMU: new version 3.107
- updated CPAN download location
- corrected license to match upstream Perl terms
- fixes:
  + CVE-2026-155034: fix XS stash use-after-free.
  + CVE-2026-155035: confine compiled template paths.
  + CVE-2026-155036: restrict String output filters.
  + CVE-2026-155037: harden ttree permissions and links.
  + CVE-2026-155039: escape Image plugin attributes.
  + CVE-2026-155040: harden variable interpolation.
  + CVE-2026-155041: reject package-qualified methods.
  + CVE-2026-155042: quote generated Perl strings safely.
  + CVE-2026-155043: protect template document internals.
  + CVE-2026-155044: enforce private hash members.
  + CVE-2026-155045: isolate filter aliases per request.
  + CVE-2026-155046: fix XS stash stack underflow.

* Thu Oct 15 2026 Vitaly Lipatov <lav@altlinux.ru> 3.106-alt1
- NMU: new version 3.106
- refreshed initialize-variable patch
- security fixes:
  + CVE-2026-5090: escape single quotes in html_filter and HTML.escape.

* Fri Apr 04 2025 Igor Vlasenko <viy@altlinux.org> 3.102-alt1
- automated CPAN update

* Thu Aug 18 2022 Igor Vlasenko <viy@altlinux.org> 3.101-alt1
- new version

* Thu Apr 28 2022 Igor Vlasenko <viy@altlinux.org> 3.100-alt1
- new version

* Wed Dec 15 2021 Igor Vlasenko <viy@altlinux.org> 3.010-alt1
- new version

* Wed Sep 02 2020 Igor Vlasenko <viy@altlinux.ru> 3.009-alt2
- restored patch2

* Wed Sep 02 2020 Igor Vlasenko <viy@altlinux.ru> 3.009-alt1
- new version
- mcpain@'s alt bugzilla patches made optional (closes: #38635)

* Mon Apr 06 2020 Igor Vlasenko <viy@altlinux.ru> 3.008-alt1
- new version

* Tue Mar 24 2020 Oleg Solovyov <mcpain@altlinux.org> 3.007-alt2
- Fixes for ALT Linux Bugzilla:
  + do not use an uninitialized variable
  + do not use rel2abs, it taints variables
  + encode to utf8 before matching

* Wed Feb 12 2020 Igor Vlasenko <viy@altlinux.ru> 3.007-alt1
- automated CPAN update

* Wed Jan 22 2020 Igor Vlasenko <viy@altlinux.ru> 3.006-alt1
- automated CPAN update

* Wed Jan 08 2020 Igor Vlasenko <viy@altlinux.ru> 3.003-alt1
- automated CPAN update

* Sun May 12 2019 Igor Vlasenko <viy@altlinux.ru> 2.29-alt1
- automated CPAN update

* Thu Jan 24 2019 Igor Vlasenko <viy@altlinux.ru> 2.28-alt1.1
- rebuild with new perl 5.28.1

* Wed Oct 24 2018 Igor Vlasenko <viy@altlinux.ru> 2.28-alt1
- automated CPAN update

* Fri Dec 15 2017 Igor Vlasenko <viy@altlinux.ru> 2.27-alt2.1
- rebuild with new perl 5.26.1

* Sun Dec 10 2017 Igor Vlasenko <viy@altlinux.ru> 2.27-alt2
- patch for perl 5.26' ExtUtils::MakeMaker

* Tue May 09 2017 Igor Vlasenko <viy@altlinux.ru> 2.27-alt1
- automated CPAN update

* Fri Feb 03 2017 Igor Vlasenko <viy@altlinux.ru> 2.26-alt1.1.1.1
- rebuild with new perl 5.24.1

* Wed Nov 25 2015 Igor Vlasenko <viy@altlinux.ru> 2.26-alt1.1.1
- rebuild with new perl 5.22.0

* Tue Dec 09 2014 Igor Vlasenko <viy@altlinux.ru> 2.26-alt1.1
- rebuild with new perl 5.20.1

* Tue Oct 07 2014 Igor Vlasenko <viy@altlinux.ru> 2.26-alt1
- automated CPAN update

* Wed Aug 28 2013 Vladimir Lettiev <crux@altlinux.ru> 2.25-alt1
- 2.24 -> 2.25

* Sat Sep 01 2012 Vladimir Lettiev <crux@altlinux.ru> 2.24-alt1
- 2.22 -> 2.24
- built for perl-5.16

* Sun Oct 09 2011 Alexey Tourbin <at@altlinux.ru> 2.22-alt1.2
- rebuilt for perl-5.14
- disabled dependency on Apache::Util (ALT#24241)

* Sun Nov 07 2010 Vladimir Lettiev <crux@altlinux.ru> 2.22-alt1.1
- rebuilt with perl 5.12

* Thu Apr 08 2010 Alexey Tourbin <at@altlinux.ru> 2.22-alt1
- 2.19 -> 2.22

* Fri Apr 25 2008 Alexey Tourbin <at@altlinux.ru> 2.19-alt1
- 2.15 -> 2.19
- packaged extras under %_datadir/tt2

* Tue Jun 13 2006 Alexey Tourbin <at@altlinux.ru> 2.15-alt1
- 2.14 -> 2.15
- excerpt from Changes:
  * Moved all XML plugins and related tests into a separate Template-XML
    distribution.
  * Moved DBI plugin and tests into Template-DBI distribution.
  * Moved GD plugins and tests into Template-GD distribution.

* Wed Oct 06 2004 Alexey Tourbin <at@altlinux.ru> 2.14-alt1
- 2.13 -> 2.14
- disabled gd test 7 because of libpng-1.2.7 optimizations

* Fri Apr 16 2004 Alexey Tourbin <at@altlinux.ru> 2.13-alt1
- 2.10 -> 2.13
- dropped `hack provides', recent file(1) is required for build

* Mon Sep 29 2003 Alexey Tourbin <at@altlinux.ru> 2.10-alt1
- 2.10
- full-fetaured build with all additional modules present
- all test enabled except autoform and dbi

* Tue Aug 19 2003 Alexey Gladkov <legion@altlinux.ru> 2.09-alt1.1
- Temporarily hack provides.

* Thu May 01 2003 Alexey Gladkov <legion@altlinux.ru> 2.09-alt1
- First build for ALTLinux
- spec modifications for Sisyphus
- new version 2.09

* Tue Feb 25 2003 Guillaume Rousse <g.rousse@linux-mandrake.com> 2.08-2mdk
- removed buildrequires perl(XML::DOM), redundant with perl-libxml-enno

* Sun Sep 22 2002 Oden Eriksson <oden.eriksson@kvikkjokk.net> 2.08-1mdk
- new version
- adjust requires and buildrequires
- misc spec file fixes

* Fri Jul 19 2002 Pixel <pixel@mandrakesoft.com> 2.07-1mdk
- new release
- rebuild for perl 5.8.0
- cleanup
- drop the patch (!?)

* Wed Apr 10 2002 Warly <warly@mandrakesoft.com> 2.06-1mdk
- mandrake packages

* Sat Nov 10 2001 Aleksey Nogin <ayn2@cornell.edu>
- initial package, adapted from perl-Digest-MD5
