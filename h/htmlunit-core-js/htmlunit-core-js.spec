Name: htmlunit-core-js
Version: 4.21.0
Release: alt1

Summary: JavaScript engine for HtmlUnit
License: MPL-2.0 and Apache-2.0
Group: Development/Java
URL: https://github.com/HtmlUnit/htmlunit-core-js
VCS: https://github.com/HtmlUnit/htmlunit-core-js.git
BuildArch: noarch

Source0: %name-%version.tar
Source1: htmlunit-rhino-fork-%version.tar
Patch0: 0001-Allow-building-HtmlUnit-Core-JS-with-the-archived-co.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires: mvn(org.apache.maven.plugins:maven-clean-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-resources-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)

%description
JavaScript engine built from the HtmlUnit fork of Mozilla Rhino.
The two matching upstream source releases supply the engine and its
relocation rules and tests.

%prep
%setup -a 1
%autopatch -p1
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :central-publishing-maven-plugin
cp -p htmlunit-rhino-fork-%version/LICENSE.txt LICENSE-Rhino.txt

%build
%mvn_build -s -j -- -Drhino.source="$PWD/htmlunit-rhino-fork-%version"

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE.txt LICENSE-Rhino.txt

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 4.21.0-alt1
- New version.

* Sat May 25 2019 Igor Vlasenko <viy@altlinux.ru> 0:2.23-alt1_6jpp8
- new version

* Tue Feb 05 2019 Igor Vlasenko <viy@altlinux.ru> 0:2.23-alt1_5jpp8
- fc29 update

* Sun Apr 15 2018 Igor Vlasenko <viy@altlinux.ru> 0:2.23-alt1_4jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 0:2.23-alt1_3jpp8
- fc27 update

* Thu Nov 02 2017 Igor Vlasenko <viy@altlinux.ru> 0:2.23-alt1_2jpp8
- new version

* Tue Nov 22 2016 Igor Vlasenko <viy@altlinux.ru> 0:2.17-alt1_3jpp8
- new fc release

* Tue Feb 02 2016 Igor Vlasenko <viy@altlinux.ru> 0:2.17-alt1_1jpp8
- new version

* Mon Sep 08 2014 Igor Vlasenko <viy@altlinux.ru> 0:2.9-alt2_5jpp7
- new release

* Mon Jul 28 2014 Igor Vlasenko <viy@altlinux.ru> 0:2.9-alt2_4jpp7
- new release

* Mon Jul 14 2014 Igor Vlasenko <viy@altlinux.ru> 0:2.9-alt2_3jpp7
- NMU rebuild to move poms and fragments

* Thu Sep 06 2012 Igor Vlasenko <viy@altlinux.ru> 0:2.9-alt1_3jpp7
- new release

* Sun Feb 13 2011 Igor Vlasenko <viy@altlinux.ru> 0:2.8-alt1_3jpp6
- new version

* Fri Sep 03 2010 Igor Vlasenko <viy@altlinux.ru> 0:2.4-alt1_2jpp6
- new version
