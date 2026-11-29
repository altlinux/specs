%define _unpackaged_files_terminate_build 1

Name: reactor-pool
Version: 1.2.8
Release: alt1

Summary: Reactive object pool for Project Reactor
License: Apache-2.0
Group: Development/Java
URL: https://github.com/reactor/reactor-pool
VCS: https://github.com/reactor/reactor-pool.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Build-Reactor-Pool-with-the-system-Gradle-and-librar.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: biz-aQute-bnd-gradle-plugins
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(ch.qos.logback:logback-classic)
BuildRequires: mvn(io.micrometer:micrometer-core)
BuildRequires: mvn(io.projectreactor:reactor-core)
BuildRequires: mvn(io.projectreactor:reactor-test)
BuildRequires: mvn(io.reactivex.rxjava3:rxjava)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.awaitility:awaitility)
BuildRequires: mvn(org.hdrhistogram:HdrHistogram)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.slf4j:jcl-over-slf4j)

%description
An asynchronous resource pool for Project Reactor applications.

%package micrometer
Summary: Micrometer metrics for Reactor Pool
Group: Development/Java

%description micrometer
Record Reactor Pool metrics in a Micrometer registry.

%prep
%setup
%autopatch -p1

%build
%gradle_publish

%install
%mvn_package :reactor-pool-micrometer micrometer
%gradle_register --artifacts=reactor-pool-
%gradle_install

%check
%gradle_check

%files -f .mfiles
%doc LICENSE

%files micrometer -f .mfiles-micrometer

%changelog

* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 1.2.8-alt1

- Initial build for ALT.
