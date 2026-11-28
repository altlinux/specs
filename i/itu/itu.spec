Name: itu
Version: 1.17.0
Release: alt1
Summary: RFC 3339 date and time parser and formatter for Java
License: Apache-2.0
Group: Development/Java
URL: https://github.com/ethlo/itu
VCS: https://github.com/ethlo/itu.git

Source0: %name-%version.tar
Source1: itu-small.pro

BuildArch: noarch
BuildRequires(pre): rpm-macros-java
BuildRequires: java-17-openjdk-devel
BuildRequires: java-1.8.0-openjdk-headless
BuildRequires: maven-local
BuildRequires: proguard
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.moditect:moditect-maven-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)

%description
Internet Time Utility parses and formats dates, times and durations, including
the RFC 3339 profile of ISO 8601 and the W3C formats.

%package javadoc
Summary: API documentation for Internet Time Utility
Group: Development/Documentation

%description javadoc
API documentation for Internet Time Utility.

%prep
%setup
%pom_xpath_set /pom:project/pom:version %version
# Compile the shipped classes against the Java 8 API used by ProGuard.
%pom_xpath_inject 'pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-compiler-plugin"]' '<executions><execution><id>default-compile</id><configuration><release>8</release></configuration></execution></executions>'
%pom_remove_dep com.code-intelligence:jazzer-junit
# Keep Jazzer sources and exclude only their compilation in the offline build.
%pom_xpath_inject 'pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration' '<testExcludes><testExclude>com/ethlo/time/fuzzer/**</testExclude></testExcludes>'
# The logging facade and backend are test-scoped and unused by the tests.
%pom_remove_dep org.slf4j:slf4j-api
%pom_remove_dep ch.qos.logback:logback-classic
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :versions-maven-plugin
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :license-maven-plugin
%pom_xpath_remove '/pom:project/pom:build/pom:extensions/pom:extension[pom:artifactId="wagon-ssh"]'
%pom_xpath_remove '/pom:project/pom:profiles/pom:profile[pom:id="proguard"]'

%build
# Keep the published small classifier in the same module RPM.
%mvn_package com.ethlo.time:itu:jar:small:%version __default
# Include the executable README examples alongside the standard test names.
%mvn_build -- -Dtest='Test*,*Test,*Tests,*TestCase,*Samples'
# The published small JAR is Java 8 bytecode without a JPMS descriptor.
# Use the Java 8 runtime as the shrinker's library classpath.
runtime_jar=$(rpm -ql java-1.8.0-openjdk-headless | sed -n "\|/jre/lib/rt.jar$|p")
test -f "$runtime_jar"
proguard @%SOURCE1 \
    -injars 'target/%name-%version.jar(!META-INF/versions/**)' \
    -outjars target/%name-%version-small.jar \
    -libraryjars "$runtime_jar"
%mvn_artifact com.ethlo.time:itu:jar:small:%version target/%name-%version-small.jar

%install
%mvn_install

%files -f .mfiles
%doc LICENSE CREDITS.md

%files javadoc -f .mfiles-javadoc

%changelog
* Thu Nov 26 2026 Ivan Khanas <xeno@altlinux.org> 1.17.0-alt1
- Initial build for ALT.
