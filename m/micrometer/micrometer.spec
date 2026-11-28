%define _unpackaged_files_terminate_build 1

Name: micrometer
Version: 1.16.8
Release: alt2

Summary: JVM application metrics facade
License: Apache-2.0
Group: Development/Java
Url: https://github.com/micrometer-metrics/micrometer
VCS: https://github.com/micrometer-metrics/micrometer.git

Source0: %name-%version.tar
Patch0: %name-%version-alt-build.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: rpm-build-java-osgi
BuildRequires: xgradle
BuildRequires: mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires: mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires: mvn(com.google.code.findbugs:jsr305)
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(com.squareup.okhttp3:okhttp)
BuildRequires: mvn(io.micrometer:context-propagation)
BuildRequires: mvn(io.prometheus:simpleclient_common)
BuildRequires: mvn(org.aspectj:aspectjrt)
BuildRequires: mvn(org.hdrhistogram:HdrHistogram)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.latencyutils:LatencyUtils)
BuildRequires: mvn(org.slf4j:slf4j-api)
BuildRequires: mvn(com.tngtech.archunit:archunit-junit5-api)
BuildRequires: mvn(com.tngtech.archunit:archunit-junit5-engine)
BuildRequires: mvn(jakarta.jms:jakarta.jms-api)
BuildRequires: mvn(jakarta.mail:jakarta.mail-api)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.awaitility:awaitility)
BuildRequires: mvn(org.eclipse.angus:angus-mail)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.mockito:mockito-core)

%description
Micrometer provides a vendor-neutral facade for application metrics.
This ALT profile includes commons, observation, core, Java 11/21 extensions,
and health, Datadog, Elasticsearch and Prometheus registries. Core includes
JVM, system and JDBC instrumentation, plus Caffeine, Guava and OkHttp
integrations.
Other external framework binders, Kotlin extensions and
Dropwizard instrumentation are not included. AspectJ annotations and aspect
classes are present; compile-time woven aspectOf accessors are not generated.

%package jakarta9
Summary: Micrometer instrumentation for Jakarta Messaging and Mail
Group: Development/Java

%description jakarta9
Observation and metrics instrumentation for Jakarta Messaging and Mail.

%package observation-test
Summary: Micrometer Observation test support
Group: Development/Java

%description observation-test
Test registries and assertions for Micrometer Observation extensions.

%package registry-prometheus-simpleclient
Summary: Micrometer registry for the Prometheus Simpleclient
Group: Development/Java

%description registry-prometheus-simpleclient
Exports Micrometer metrics with the Prometheus Simpleclient API.

%prep
%setup -q
%autopatch -p1

%build
# Gradle 9.7 cannot parse JDK 27 class files (major 71).
%gradle_publish

%install
%mvn_package :micrometer-jakarta9 jakarta9
%mvn_package :micrometer-observation-test observation-test
%mvn_package io.micrometer:micrometer-registry-prometheus-simpleclient \
    registry-prometheus-simpleclient
%gradle_register --artifacts=micrometer- \
    --exclude-artifacts=micrometer-bom-
%gradle_register_bom --artifacts=micrometer-bom-
%gradle_install

%check
%gradle_check -p micrometer-jakarta9
%gradle_check -p micrometer-observation-test

%files -f .mfiles
%doc README.md
%doc LICENSE NOTICE

%files jakarta9 -f .mfiles-jakarta9

%files observation-test -f .mfiles-observation-test

%files registry-prometheus-simpleclient -f .mfiles-registry-prometheus-simpleclient

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 1.16.8-alt2
- Package Jakarta Messaging and Mail instrumentation.
- Package the observation test kit.
- Package the Prometheus Simpleclient registry.

* Thu Oct 29 2026 Ivan Khanas <xeno@altlinux.org> 1.16.8-alt1
- Initial build for ALT.
