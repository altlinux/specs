Name: htmlunit
Version: 4.21.0
Release: alt1

Summary: Headless browser for Java applications
License: Apache-2.0
Group: Development/Java
URL: https://github.com/HtmlUnit/htmlunit
VCS: https://github.com/HtmlUnit/htmlunit.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Use-the-system-Jetty-12-WebSocket-client.patch
Patch1: 0002-Decode-Brotli-responses-with-the-system-Java-library.patch
Patch2: 0003-Use-the-installed-Xerces-implementation-on-modular-JDKs.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(commons-io:commons-io)
BuildRequires: mvn(commons-logging:commons-logging)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.httpcomponents:httpmime)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.brotli:dec)
BuildRequires: mvn(org.eclipse.jetty.websocket:jetty-websocket-jetty-client)
BuildRequires: mvn(org.htmlunit:htmlunit-core-js)
BuildRequires: mvn(org.htmlunit:htmlunit-csp)
BuildRequires: mvn(org.htmlunit:htmlunit-cssparser)
BuildRequires: mvn(org.htmlunit:htmlunit-xpath)
BuildRequires: mvn(org.htmlunit:neko-htmlunit)
BuildRequires: mvn(xerces:xercesImpl)

%description
HtmlUnit simulates a browser for Java applications and tests.
It supports HTML, JavaScript, CSS, HTTP, and WebSockets.

%prep
%setup
%autopatch -p1
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :spotbugs-maven-plugin

# The compile probe skips upstream browser tests and their Jetty 9 and PHP stack.
%pom_xpath_remove \
    'pom:project/pom:dependencies/pom:dependency[pom:scope="test"]'

%build
%mvn_build -f -s -j

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE.txt

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 4.21.0-alt1
- New version.

* Sat May 25 2019 Igor Vlasenko <viy@altlinux.ru> 0:2.23-alt1_7jpp8
- new version

* Tue Feb 05 2019 Igor Vlasenko <viy@altlinux.ru> 0:2.23-alt1_6jpp8
- fc29 update

* Sun Apr 15 2018 Igor Vlasenko <viy@altlinux.ru> 0:2.23-alt1_5jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 0:2.23-alt1_4jpp8
- fc27 update

* Thu Nov 02 2017 Igor Vlasenko <viy@altlinux.ru> 0:2.23-alt1_3jpp8
- new version

* Fri Dec 16 2016 Igor Vlasenko <viy@altlinux.ru> 0:2.20-alt1_2jpp8
- new version

* Tue Dec 06 2016 Igor Vlasenko <viy@altlinux.ru> 0:2.19-alt1_2jpp8
- new version

* Sat Feb 06 2016 Igor Vlasenko <viy@altlinux.ru> 0:2.17-alt1_1jpp8
- java 8 mass update

* Tue Aug 26 2014 Igor Vlasenko <viy@altlinux.ru> 0:2.9-alt3_7jpp7
- new release

* Mon Jul 28 2014 Igor Vlasenko <viy@altlinux.ru> 0:2.9-alt3_5jpp7
- new release

* Mon Jul 14 2014 Igor Vlasenko <viy@altlinux.ru> 0:2.9-alt3_3jpp7
- NMU rebuild to move poms and fragments

* Tue Sep 11 2012 Igor Vlasenko <viy@altlinux.ru> 0:2.9-alt2_3jpp7
- fixed build

* Thu Sep 06 2012 Igor Vlasenko <viy@altlinux.ru> 0:2.9-alt1_3jpp7
- new release

* Thu Aug 23 2012 Igor Vlasenko <viy@altlinux.ru> 0:1.14-alt6_4jpp6
- fixed build w/new commons-parent

* Thu May 10 2012 Igor Vlasenko <viy@altlinux.ru> 0:1.14-alt5_4jpp6
- fixed build

* Tue Dec 14 2010 Igor Vlasenko <viy@altlinux.ru> 0:1.14-alt4_4jpp6
- build with velocity15

* Sat Dec 04 2010 Igor Vlasenko <viy@altlinux.ru> 0:1.14-alt3_4jpp6
- build with new jakarta-commons-lang

* Wed Nov 03 2010 Igor Vlasenko <viy@altlinux.ru> 0:1.14-alt2_4jpp6
- added BR: jetty6-servlet-2.5-api

* Thu Sep 30 2010 Igor Vlasenko <viy@altlinux.ru> 0:1.14-alt1_4jpp6
- new version

* Sat Mar 06 2010 Igor Vlasenko <viy@altlinux.ru> 0:1.14-alt1_3jpp5
- full build

* Thu Jan 29 2009 Igor Vlasenko <viy@altlinux.ru> 0:1.14-alt0.1jpp
maven 2.0.7 bootstrap
