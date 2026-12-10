Name: mutiny
Version: 1.10.0
Release: alt2

Summary: Reactive Streams programming library for Java
License: Apache-2.0
Group: Development/Java
URL: https://smallrye.io/smallrye-mutiny/
VCS: https://github.com/smallrye/smallrye-mutiny.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Build-the-Mutiny-core-module-with-the-installed-Mave.patch
Patch1: 0002-Run-the-Mutiny-Reactive-Streams-tests-with-RxJava-3.patch
Patch2: 0003-Declare-the-Mutiny-API-note-tag-in-the-offline-Javad.patch
Patch3: 0004-Publish-the-emitOn-failure-before-the-terminal-state.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(io.reactivex.rxjava3:rxjava)
BuildRequires: mvn(io.smallrye:jandex-maven-plugin)
BuildRequires: mvn(io.smallrye.common:smallrye-common-annotation)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.awaitility:awaitility)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.moditect:moditect-maven-plugin)
BuildRequires: mvn(org.reactivestreams:reactive-streams)

%description
Reactive Streams implementations and operators for asynchronous Java
applications. Includes the Mutiny Uni and Multi APIs used by Spring.

%prep
%setup
%autopatch -p1
%mvn_package :mutiny-test-utils __noinstall

%build
%mvn_build -j -- -pl implementation -am

%install
%mvn_install

%files -f .mfiles
%doc LICENSE

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 1.10.0-alt2
- Fix FTBFS: publish the emitOn failure before setting done.

* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 1.10.0-alt1
- Initial build for ALT.
