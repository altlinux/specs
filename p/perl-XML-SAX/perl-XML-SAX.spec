%define _unpackaged_files_terminate_build 1
%define dist XML-SAX
Name: perl-%dist
Version: 1.02
Release: alt2.1

Summary: Simple API for XML
License: Artistic-1.0-Perl OR GPL-1.0-or-later
Group: Development/Perl

URL: %CPAN %dist
Source0: http://www.cpan.org/authors/id/G/GR/GRANTM/%{dist}-%{version}.tar.gz

BuildArch: noarch

BuildRequires: perl-Encode perl-XML-NamespaceSupport perl-XML-SAX-Base perl-autodie perl-devel

# only loaded on demand to fetch XML by a network URI
%filter_from_requires /^perl(LWP.UserAgent.pm)/d

%description
XML::SAX is a SAX parser access API for Perl. It includes classes
and APIs required for implementing SAX drivers, along with a factory
class for returning any SAX parser installed on the user's system.

%prep
%setup -n %{dist}-%{version}

# disable ParserDetails.ini update
sed -i- '/^sub MY::install/s/MY/notMY/' Makefile.PL

%build
%perl_vendor_build

%install
%perl_vendor_install

touch %buildroot%perl_vendor_privlib/XML/SAX/ParserDetails.ini

%post
if [ ! -s %perl_vendor_privlib/XML/SAX/ParserDetails.ini ]; then
    perl -MXML::SAX -e 'XML::SAX->add_parser(q(XML::SAX::PurePerl))->save_parsers()' 2>/dev/null || :
fi

%files
%doc README Changes
%doc %perl_vendor_privlib/XML/SAX/*.pod
%dir %perl_vendor_privlib/XML
%dir %perl_vendor_privlib/XML/SAX
%perl_vendor_privlib/XML/SAX.pm
%perl_vendor_privlib/XML/SAX/*.pm
%perl_vendor_privlib/XML/SAX/PurePerl*
%ghost %perl_vendor_privlib/XML/SAX/ParserDetails.ini

%changelog
* Tue Dec 22 2026 Vitaly Lipatov <lav@altlinux.ru> 1.02-alt2.1
- NMU: drop the hard dependency on perl(LWP/UserAgent.pm), it is only needed
  to fetch XML by a network URI (closes: #61813).

* Wed Oct 21 2026 Alexey Shabalin <shaba@altlinux.org> 1.02-alt2
- Remove the dependency on XML-LibXML and register PurePerl by default.

* Mon Jun 17 2019 Igor Vlasenko <viy@altlinux.ru> 1.02-alt1
- automated CPAN update

* Mon Feb 19 2018 Igor Vlasenko <viy@altlinux.ru> 1.00-alt1
- automated CPAN update

* Mon Nov 18 2013 Igor Vlasenko <viy@altlinux.ru> 0.99-alt2
- returned XML/SAX/PurePerl* (required by other modules)

* Thu Oct 06 2011 Alexey Tourbin <at@altlinux.ru> 0.99-alt1
- 0.96 -> 0.99

* Mon Nov 15 2010 Vladimir Lettiev <crux@altlinux.ru> 0.96-alt2
- reverted previous changes (Closes: #24563)

* Sun Nov 07 2010 Vladimir Lettiev <crux@altlinux.ru> 0.96-alt1.1
- rebuilt with perl 5.12
- temporary break circular dependency on perl-XML-LibXML

* Tue Sep 16 2008 Alexey Tourbin <at@altlinux.ru> 0.96-alt1
- 0.16 -> 0.96

* Tue Mar 04 2008 Alexey Tourbin <at@altlinux.ru> 0.16-alt2
- changed default driver: XML::LibXML::SAX::Parser -> XML::LibXML::SAX

* Thu Jul 26 2007 Alexey Tourbin <at@altlinux.ru> 0.16-alt1
- 0.15 -> 0.16

* Tue Feb 27 2007 Alexey Tourbin <at@altlinux.ru> 0.15-alt1
- 0.14 -> 0.15

* Tue May 30 2006 Alexey Tourbin <at@altlinux.ru> 0.14-alt2
- got rid of /etc/perl5/XML/SAX/ParserDetails.ini
- XML::SAX::PurePerl not packaged

* Wed Apr 26 2006 Alexey Tourbin <at@altlinux.ru> 0.14-alt1
- 0.12 -> 0.14

* Sun Dec 19 2004 Alexey Tourbin <at@altlinux.ru> 0.12-alt5
- rebuild in new environment
- new subpackage: %name-PurePerl
- manual pages not packaged (use perldoc)

* Tue Aug 03 2004 Alexey Tourbin <at@altlinux.ru> 0.12-alt4
- removed %_sysconfdir/rpm/macros.d/%name
- removed triggers that register/unregister XML::SAX::PurePerl
- added dependency on XML::LibXML::SAX::Parser (the best parser backend)

* Wed Apr 28 2004 Alexey Tourbin <at@altlinux.ru> 0.12-alt3
- %_sysconfdir/rpm/macros.d/%name: regisger/unregister SAX API parsers
- added triggers that register/unregister XML::SAX::PurePerl

* Thu Sep 04 2003 Alexey Tourbin <at@altlinux.ru> 0.12-alt2
- buildreq re-applied (fixes build in the hasher)
- descriptions updated

* Fri Mar 21 2003 Stanislav Ievlev <inger@altlinux.ru> 0.12-alt1
- 0.12

* Tue Nov 12 2002 Stanislav Ievlev <inger@altlinux.ru> 0.11-alt1
- Initial release
