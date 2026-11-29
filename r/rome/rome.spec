Name: rome
Version: 2.1.0
Release: alt1

Summary: Java library for RSS and Atom feeds
License: Apache-2.0
Group: Development/Java
URL: https://rometools.github.io/rome/
VCS: https://github.com/rometools/rome
Source: %name-%version.tar
Patch0: alt-use-system-bnd.patch
Patch1: alt-use-local-jdk-test-server.patch
Patch2: alt-test-locale-data.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.jdom:jdom2)
BuildRequires: mvn(org.slf4j:slf4j-api:2)
BuildRequires: mvn(org.xmlunit:xmlunit-legacy)

%description
ROME parses and generates RSS and Atom feeds.

%package modules
Summary: RSS and Atom extensions for ROME
Group: Development/Java

%description modules
Extensions for common feed modules such as Media RSS.

%package opml
Summary: OPML support for ROME
Group: Development/Java

%description opml
An OPML parser and generator for ROME.

%package utils
Summary: Shared utility classes for ROME
Group: Development/Java

%description utils
Shared utility classes for the ROME libraries.

%prep
%setup -q
%autopatch -p1
%pom_remove_plugin org.sonatype.plugins:nexus-staging-maven-plugin
%pom_remove_dep com.github.tomakehurst:wiremock . rome
%pom_change_dep xmlunit:xmlunit org.xmlunit:xmlunit-legacy:2.11.0 \
    . rome-modules rome-opml
%pom_change_dep org.hamcrest:hamcrest-library org.hamcrest:hamcrest:3.0 \
    . rome-utils rome-modules rome-opml
%pom_change_dep org.slf4j:slf4j-api org.slf4j:slf4j-api:2.0.18
%pom_change_dep ch.qos.logback:logback-classic ch.qos.logback:logback-classic:1.6.7
%pom_xpath_set 'pom:properties/pom:revision' %version

%build
%mvn_package :rome-parent %name
%mvn_package :rome %name
%mvn_package :rome-modules %name-modules
%mvn_package :rome-opml %name-opml
%mvn_package :rome-utils %name-utils
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE README.md

%files modules -f .mfiles-%name-modules
%files opml -f .mfiles-%name-opml
%files utils -f .mfiles-%name-utils

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 2.1.0-alt1
- New version.

* Sat Feb 15 2020 Igor Vlasenko <viy@altlinux.ru> 1.7.0-alt1_8jpp8
- fc update

* Mon May 27 2019 Igor Vlasenko <viy@altlinux.ru> 1.7.0-alt1_7jpp8
- new version

* Thu Apr 19 2018 Igor Vlasenko <viy@altlinux.ru> 1.7.0-alt1_4jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 1.7.0-alt1_3jpp8
- fc27 update

* Wed Nov 01 2017 Igor Vlasenko <viy@altlinux.ru> 1.7.0-alt1_2jpp8
- new jpp release

* Tue Nov 22 2016 Igor Vlasenko <viy@altlinux.ru> 0.9-alt3_20jpp8
- new fc release

* Tue Feb 02 2016 Igor Vlasenko <viy@altlinux.ru> 0.9-alt3_19jpp8
- new version

* Mon Sep 08 2014 Igor Vlasenko <viy@altlinux.ru> 0.9-alt3_14jpp7
- new release

* Mon Jul 28 2014 Igor Vlasenko <viy@altlinux.ru> 0.9-alt3_13jpp7
- new release

* Mon Jul 14 2014 Igor Vlasenko <viy@altlinux.ru> 0.9-alt3_12jpp7
- NMU rebuild to move poms and fragments

* Thu Sep 13 2012 Igor Vlasenko <viy@altlinux.ru> 0.9-alt2_12jpp7
- fc version

* Wed Sep 07 2011 Igor Vlasenko <viy@altlinux.ru> 0.9-alt2_7jpp6
- update to new release by jppimport

* Mon Jan 03 2011 Igor Vlasenko <viy@altlinux.ru> 0.9-alt2_1jpp5
- fixed build

* Fri Jan 02 2009 Igor Vlasenko <viy@altlinux.ru> 0.9-alt1_1jpp5
- new version
