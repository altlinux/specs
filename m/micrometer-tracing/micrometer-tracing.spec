%define _unpackaged_files_terminate_build 1

Name: micrometer-tracing
Version: 1.6.0
Release: alt1

Summary: Distributed tracing API for Micrometer
License: Apache-2.0
Group: Development/Java
URL: https://github.com/micrometer-metrics/tracing
VCS: https://github.com/micrometer-metrics/tracing.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Build-the-Micrometer-Tracing-API-offline.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(aopalliance:aopalliance)
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(io.micrometer:context-propagation)
BuildRequires: mvn(io.micrometer:micrometer-core)
BuildRequires: mvn(io.micrometer:micrometer-observation)
BuildRequires: mvn(io.projectreactor:reactor-core)
BuildRequires: mvn(org.apache.logging.log4j:log4j-core)
BuildRequires: mvn(org.aspectj:aspectjweaver)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.mockito:mockito-junit-jupiter)

%description
Micrometer Tracing provides an API for spans, trace context, and
tracing observations.

%prep
%setup
%autopatch -p1

%build
%gradle_publish

%install
%gradle_register --artifacts=micrometer-tracing-
%gradle_install

%check
%gradle_check

%files -f .mfiles
%doc LICENSE NOTICE

%changelog

* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 1.6.0-alt1

- Initial build for ALT.
