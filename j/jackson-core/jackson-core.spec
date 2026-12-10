%define _unpackaged_files_terminate_build 1

Name:           jackson-core
Version:        2.23.0
Release:        alt1

Summary:        Core part of Jackson
License:        Apache-2.0
Group:          Development/Java
URL:            https://github.com/FasterXML/jackson-core
VCS:            https://github.com/FasterXML/jackson-core.git
BuildArch:      noarch

Source0:        %name-%version.tar

Patch0:         0001-Require-fastdoubleparser-module.patch

BuildRequires(pre):  rpm-macros-java
BuildRequires:  jpackage-default
BuildRequires:  maven-local

BuildRequires:  mvn(ch.randelshofer:fastdoubleparser)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.moditect:moditect-maven-plugin)

%description
Core part of Jackson that defines Streaming API as well
as basic shared abstractions.

%javadoc_package

%prep
%setup
%autopatch -p1

# Remove plugins unnecessary for RPM builds
%pom_remove_plugin ":maven-enforcer-plugin"
%pom_remove_plugin "org.jacoco:jacoco-maven-plugin"

# Remove shade plugin to get a jar with JPMS support.
%pom_remove_plugin ":maven-shade-plugin"

%pom_remove_plugin :gradle-module-metadata-maven-plugin
%pom_remove_plugin :cyclonedx-maven-plugin

# The parser is supplied as a separate jar rather than shaded into jackson-core.
%pom_xpath_set pom:properties/pom:osgi.import '*'

%mvn_file : %name

%build
%mvn_build

%install
%mvn_install

%files -f .mfiles
%doc README.md release-notes/*
%doc LICENSE

%changelog
* Wed Dec 02 2026 Evgeniy Serov <scala@altlinux.org> 2.23.0-alt1
- Updated to 2.23.0.
- Switched build dependencies to Maven coordinates.

* Thu Nov 26 2026 Pavel Skrylev <majioa@altlinux.org> 2.22.4-alt1
- ^ 2.22.1 -> 2.22.4

* Fri Aug 07 2026 Evgeniy Serov <scala@altlinux.org> 2.22.1-alt1
- Updated to 2.22.1.
- Enabled javadoc.

* Thu May 28 2026 Ilfat Aminov <aminov@altlinux.org> 2.20.1-alt4
- fix moditect dependency

* Thu Apr 02 2026 Anton Meleshnikov <alton@altlinux.org> 2.20.1-alt3
- FTBFS fix.

* Mon Nov 10 2025 Ivan Khanas <xeno@altlinux.org> 2.20.1-alt2
- Add JPMS support.

* Fri Nov 08 2025 Ivan Khanas <xeno@altlinux.org> 2.20.1-alt1
- New version.

* Fri Jul 01 2022 Igor Vlasenko <viy@altlinux.org> 2.11.4-alt1_7jpp11
- update

* Wed Aug 04 2021 Igor Vlasenko <viy@altlinux.org> 2.11.4-alt1_4jpp11
- update

* Thu Jun 10 2021 Igor Vlasenko <viy@altlinux.org> 2.11.4-alt1_2jpp11
- new version

* Tue Jun 01 2021 Igor Vlasenko <viy@altlinux.org> 2.11.2-alt1_1jpp11
- new version

* Wed May 12 2021 Igor Vlasenko <viy@altlinux.org> 2.10.2-alt1_2jpp8
- new version

* Fri Oct 09 2020 Igor Vlasenko <viy@altlinux.ru> 2.9.9-alt1_1jpp8
- new version

* Sat Jul 13 2019 Igor Vlasenko <viy@altlinux.ru> 2.9.8-alt1_1jpp8
- new version

* Tue Feb 05 2019 Igor Vlasenko <viy@altlinux.ru> 2.9.4-alt1_3jpp8
- fc29 update

* Tue May 15 2018 Igor Vlasenko <viy@altlinux.ru> 2.9.4-alt1_2jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 2.7.6-alt1_3jpp8
- fc27 update

* Sun Oct 22 2017 Igor Vlasenko <viy@altlinux.ru> 2.7.6-alt1_2jpp8
- new jpp release

* Fri Dec 16 2016 Igor Vlasenko <viy@altlinux.ru> 2.7.6-alt1_1jpp8
- new version

* Tue Dec 06 2016 Igor Vlasenko <viy@altlinux.ru> 2.6.3-alt1_2jpp8
- new version

* Wed Feb 03 2016 Igor Vlasenko <viy@altlinux.ru> 2.5.0-alt1_2jpp8
- new version

* Thu Jan 28 2016 Igor Vlasenko <viy@altlinux.ru> 2.5.0-alt0.1jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

