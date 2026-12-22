Name:           snakeyaml
Version:        2.7
Release:        alt1

Summary:        YAML parser and emitter for Java
License:        Apache-2.0
Group:          Development/Java
URL:            https://codeberg.org/snakeyaml/snakeyaml
VCS:            https://codeberg.org/snakeyaml/snakeyaml.git

Source:         %name-%version.tar

BuildRequires(pre):  rpm-macros-java
BuildRequires:  maven-local
BuildRequires:  java-21-openjdk-devel

BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.openjdk.jmh:jmh-core)
BuildRequires:  mvn(org.openjdk.jmh:jmh-generator-annprocess)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.velocity:velocity-engine-core)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(org.projectlombok:lombok)
BuildRequires:  mvn(com.fasterxml.jackson.dataformat:jackson-dataformat-yaml)

BuildArch:      noarch

%description
SnakeYAML features:
    * a complete YAML 1.1 parser. In particular,
      SnakeYAML can parse all examples from the specification.
    * Unicode support including UTF-8/UTF-16 input/output.
    * high-level API for serializing and deserializing
      native Java objects.
    * support for all types from the YAML types repository.
    * relatively sensible error messages.
    * when you plan to feed the parser with untrusted data please study the
      settings which allow to restrict incoming data.

%javadoc_package

%prep
%setup

%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :formatter-maven-plugin
%pom_remove_plugin :maven-source-plugin

%pom_xpath_set pom:build/pom:testResources/pom:testResource/pom:filtering false
%pom_xpath_inject pom:build/pom:testResources/pom:testResource '
    <excludes>
        <exclude>org/yaml/snakeyaml/issues/issue318/classpath.properties</exclude>
    </excludes>'
%pom_xpath_inject pom:build/pom:testResources '
    <testResource>
        <directory>src/test/resources</directory>
        <filtering>true</filtering>
        <includes>
            <include>org/yaml/snakeyaml/issues/issue318/classpath.properties</include>
        </includes>
    </testResource>'

%build
# Deep-nesting tests need more stack on the 32-bit JVM.
if [ "$(getconf LONG_BIT)" = 32 ]; then
    export JDK_JAVA_OPTIONS="${JDK_JAVA_OPTIONS:+$JDK_JAVA_OPTIONS }-Xss2m"
fi
%mvn_build

%install
%mvn_install

%files -f .mfiles
%doc LICENSE.txt

%changelog
* Tue Nov 17 2026 Ivan Khanas <xeno@altlinux.org> 2.7-alt1
- New version.

* Mon May 11 2026 Arseniy Kostevich <faux@altlinux.org> 2.5-alt2
- Build without jackson-dataformats-text.

* Wed Mar 04 2026 Evgeniy Serov <scala@altlinux.org> 2.5-alt1.1
- Cosmetic fixes.

* Sat Dec 27 2025 Evgeniy Serov <scala@altlinux.org> 2.5-alt1
- updated to 2.5
- removed import.info

* Wed Aug 04 2021 Igor Vlasenko <viy@altlinux.org> 1.27-alt1_4jpp11
- update

* Thu Jun 10 2021 Igor Vlasenko <viy@altlinux.org> 1.27-alt1_2jpp11
- new version

* Tue Jun 01 2021 Igor Vlasenko <viy@altlinux.org> 1.26-alt1_4jpp11
- new version

* Thu Apr 29 2021 Igor Vlasenko <viy@altlinux.org> 1.25-alt1_4jpp11
- update

* Fri Oct 09 2020 Igor Vlasenko <viy@altlinux.ru> 1.25-alt1_1jpp8
- new version

* Sun May 26 2019 Igor Vlasenko <viy@altlinux.ru> 1.17-alt1_7jpp8
- new version

* Thu Apr 19 2018 Igor Vlasenko <viy@altlinux.ru> 1.17-alt1_5jpp8
- java update

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 1.17-alt1_4jpp8
- fc27 update

* Wed Oct 18 2017 Igor Vlasenko <viy@altlinux.ru> 1.17-alt1_3jpp8
- new jpp release

* Tue Dec 06 2016 Igor Vlasenko <viy@altlinux.ru> 1.16-alt1_2jpp8
- new version

* Sun Feb 07 2016 Igor Vlasenko <viy@altlinux.ru> 1.13-alt1_9jpp8
- unbootsrap build

* Thu Jan 28 2016 Igor Vlasenko <viy@altlinux.ru> 1.13-alt0.1jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

* Mon Sep 08 2014 Igor Vlasenko <viy@altlinux.ru> 1.11-alt1_7jpp7
- new release

* Fri Aug 01 2014 Igor Vlasenko <viy@altlinux.ru> 1.11-alt1_4jpp7
- new version

* Sun Jul 27 2014 Igor Vlasenko <viy@altlinux.ru> 1.9-alt3_3jpp7
- fixed build

* Thu Feb 14 2013 Igor Vlasenko <viy@altlinux.ru> 1.9-alt2_3jpp7
- fixed maven1 dependency

* Thu Feb 07 2013 Igor Vlasenko <viy@altlinux.ru> 1.9-alt1_3jpp7
- fc update

* Mon Oct 01 2012 Igor Vlasenko <viy@altlinux.ru> 1.9-alt1_2jpp7
- new fc release

* Sat Apr 07 2012 Igor Vlasenko <viy@altlinux.ru> 1.9-alt1_1jpp7
- new version

