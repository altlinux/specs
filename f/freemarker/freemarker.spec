%define _unpackaged_files_terminate_build 1

Name: freemarker
Version: 2.3.35
Release: alt1

Summary: The Apache FreeMarker Template Engine
Group: Development/Java
License: Apache-2.0
Url: https://freemarker.apache.org
Vcs: https://github.com/apache/freemarker
BuildArch: noarch

Source0: %name-%version.tar.gz

Patch0: 0001-Use-system-Gradle-tools-for-offline-FreeMarker-build.patch
Patch1: 0002-Keep-both-servlet-variants-in-the-RPM-build.patch
Patch2: 0003-Build-FreeMarker-for-its-upstream-Java-targets.patch
Patch3: 0004-Adapt-FreeMarker-build-logic-to-Gradle-9.patch
Patch4: 0005-Compile-against-the-matching-Servlet-API-namespaces.patch
Patch5: 0006-Resolve-JavaCC-through-the-normal-Gradle-dependency-.patch
Patch6: 0007-Carry-forward-ALT-JDOM-1.1-support.patch
Patch7: 0008-Keep-obsolete-JSP-expression-APIs-in-the-javax-varia.patch
Patch8: 0009-Use-the-system-Hamcrest-case-insensitive-matcher.patch
Patch9: 0010-Declare-Checker-annotations-used-by-FreeMarker-tests.patch
Patch10: 0011-Run-the-legacy-JavaBeans-assertion-only-on-JDK-8.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-1.8.0-openjdk-devel
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(ant:ant)
BuildRequires: mvn(avalon-logkit:avalon-logkit)
BuildRequires: mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(commons-collections:commons-collections)
BuildRequires: mvn(commons-io:commons-io)
BuildRequires: mvn(commons-lang:commons-lang)
BuildRequires: mvn(commons-logging:commons-logging)
BuildRequires: mvn(jakarta.el:jakarta.el-api)
BuildRequires: mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires: mvn(jakarta.servlet.jsp:jakarta.servlet.jsp-api)
BuildRequires: mvn(javax.servlet:javax.servlet-api)
BuildRequires: mvn(javax.servlet.jsp:jsp-api)
BuildRequires: mvn(jaxen:jaxen)
BuildRequires: mvn(jdom:jdom)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(net.java.dev.javacc:javacc)
BuildRequires: mvn(org.checkerframework:checker-qual)
BuildRequires: mvn(org.dom4j:dom4j)
BuildRequires: mvn(org.gradle.kotlin.kotlin-dsl:org.gradle.kotlin.kotlin-dsl.gradle.plugin:pom:)
BuildRequires: mvn(org.hamcrest:hamcrest-library)
BuildRequires: mvn(org.jboss.spec.javax.el:jboss-el-api_2.2_spec)
BuildRequires: mvn(org.slf4j:jcl-over-slf4j)
BuildRequires: mvn(org.slf4j:log4j-over-slf4j)
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(rhino:js)
BuildRequires: mvn(saxpath:saxpath)
BuildRequires: mvn(xalan:xalan)

%description
Apache FreeMarker is a template engine: a Java library to generate text output
(HTML web pages, e-mails, configuration files, source code, etc.) based on
templates and changing data. Templates are written in the FreeMarker Template
Language (FTL), which is a simple, specialized language (not a full-blown
programming language like PHP).

%prep
%setup
%autopatch -p1

%build
JAVA_HOME=%_jvmdir/java-21-openjdk \
    %gradle_publish -Pfreemarker.allowUnsignedReleaseBuild=true

%install
%mvn_file : %name
%gradle_register --artifacts=%name-
%gradle_install

%check
JAVA_HOME=%_jvmdir/java-21-openjdk \
    %gradle_check -Pfreemarker.allowUnsignedReleaseBuild=true

java8_bin=%_jvmdir/java-1.8.0-openjdk/bin
java8_tests=build/java8-beans-tests
java8_classpath=build/libs/%name-%version.jar:%_javadir/junit.jar
java8_classpath="$java8_classpath:%_javadir/hamcrest/hamcrest.jar"
beans_tests=freemarker-core/src/test/java/freemarker/ext/beans
mkdir -p "$java8_tests"
"$java8_bin/javac" -cp "$java8_classpath" -d "$java8_tests" \
    "$beans_tests/Java8BeansWrapperTest.java" \
    "$beans_tests/Java8DefaultMethodsBean.java" \
    "$beans_tests/Java8DefaultMethodsBeanBase.java"
"$java8_bin/java" -cp "$java8_tests:$java8_classpath" \
    org.junit.runner.JUnitCore freemarker.ext.beans.Java8BeansWrapperTest

%files -f .mfiles
%doc README.md RELEASE-NOTES
%doc --no-dereference LICENSE NOTICE

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 2.3.35-alt1
- New version.
- Build with xgradle and enable Jakarta Servlet and JSP support.

* Wed Oct 28 2026 Vitaly Lipatov <lav@altlinux.ru> 2.3.32-alt2
- fix building with current JDK and secure XML parser.

* Mon Mar 30 2026 Arseniy Kostevich <faux@altlinux.org> 2.3.32-alt1
- new version
- fix FTBFS:
  + disable JSP extension
  + fix javacc-7.patch

* Sat Jul 09 2022 Igor Vlasenko <viy@altlinux.org> 0:2.3.31-alt1_4jpp11
- new version

* Sun Jun 12 2022 Igor Vlasenko <viy@altlinux.org> 0:2.3.30-alt5_3jpp8
- build without jython

* Sat May 28 2022 Igor Vlasenko <viy@altlinux.org> 0:2.3.30-alt4_3jpp8
- build with aqute-bnd4

* Wed May 25 2022 Igor Vlasenko <viy@altlinux.org> 0:2.3.30-alt3_3jpp8
- fix for new cdi-api

* Sat Jun 12 2021 Igor Vlasenko <viy@altlinux.org> 0:2.3.30-alt2_3jpp8
- fc update

* Sun Jun 06 2021 Igor Vlasenko <viy@altlinux.org> 0:2.3.30-alt2_2jpp8
- fixed build

* Thu Jun 03 2021 Igor Vlasenko <viy@altlinux.org> 0:2.3.30-alt1_2jpp8
- new version, use jvm8

* Wed May 12 2021 Igor Vlasenko <viy@altlinux.org> 0:2.3.29-alt1_2jpp8
- new version

* Fri Oct 09 2020 Igor Vlasenko <viy@altlinux.ru> 0:2.3.28-alt1_4jpp8
- update

* Fri May 24 2019 Igor Vlasenko <viy@altlinux.ru> 0:2.3.28-alt1_2jpp8
- new version

* Tue May 15 2018 Igor Vlasenko <viy@altlinux.ru> 0:2.3.27-alt1_2jpp8
- java update

* Fri Nov 17 2017 Igor Vlasenko <viy@altlinux.ru> 0:2.3.23-alt2_5jpp8
- fixed build with new tomcat

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 0:2.3.23-alt1_5jpp8
- fc27 update

* Fri Nov 25 2016 Igor Vlasenko <viy@altlinux.ru> 0:2.3.23-alt1_2jpp8
- new version

* Sun Feb 07 2016 Igor Vlasenko <viy@altlinux.ru> 0:2.3.19-alt2_11jpp8
- java 8 mass update

* Mon Sep 08 2014 Igor Vlasenko <viy@altlinux.ru> 0:2.3.19-alt2_7jpp7
- new release

* Mon Jul 28 2014 Igor Vlasenko <viy@altlinux.ru> 0:2.3.19-alt2_5jpp7
- new release

* Mon Jul 14 2014 Igor Vlasenko <viy@altlinux.ru> 0:2.3.19-alt2_4jpp7
- NMU rebuild to move poms and fragments

* Thu Sep 13 2012 Igor Vlasenko <viy@altlinux.ru> 0:2.3.19-alt1_4jpp7
- new version

* Fri Sep 16 2011 Igor Vlasenko <viy@altlinux.ru> 0:2.3.16-alt1_2jpp6
- new version

* Sun Feb 13 2011 Igor Vlasenko <viy@altlinux.ru> 0:2.3.15-alt3_1jpp5
- fedora compat maven2 mapping added

* Wed Apr 29 2009 Igor Vlasenko <viy@altlinux.ru> 0:2.3.15-alt2_1jpp5
- fedora compat symlink added

* Mon Mar 30 2009 Igor Vlasenko <viy@altlinux.ru> 0:2.3.15-alt1_1jpp5
- new jpp release

* Thu Dec 18 2008 Igor Vlasenko <viy@altlinux.ru> 0:2.3.13-alt2_4jpp5
- raised epoch: to 0 (alt rpm quirk)

* Sat Dec 13 2008 Igor Vlasenko <viy@altlinux.ru> 2.3.13-alt1_4jpp5
- converted from JPackage by jppimport script

* Sat Nov 24 2007 Igor Vlasenko <viy@altlinux.ru> 0:2.3.6-alt1_2jpp1.7
- converted from JPackage by jppimport script
