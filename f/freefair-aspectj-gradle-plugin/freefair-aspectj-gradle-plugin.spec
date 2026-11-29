%define _unpackaged_files_terminate_build 1
%define upstream_commit b45c03552f34325523c4dd78bd5a3de357c0bb66
%define _mavenrepolocal %_builddir/%name-%version/.m2

Name: freefair-aspectj-gradle-plugin
Version: 8.13.1
Release: alt1

Summary: FreeFair AspectJ Gradle plugins
License: MIT
Group: Development/Java
URL: https://github.com/freefair/gradle-plugins
Vcs: https://github.com/freefair/gradle-plugins.git

Source0: %name-%version.tar
Patch0: offline-aspectj.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: gradle
BuildRequires: xgradle
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin-api)
BuildRequires: java-21-openjdk-devel
BuildRequires: lombok
BuildRequires: slf4j
BuildRequires: junit5
BuildRequires: assertj-core
Requires: xgradle kotlin-gradle-plugin slf4j
Provides: mvn(io.freefair.gradle:aspectj-plugin) = %version
Provides: mvn(io.freefair.gradle:aspectj-plugin:pom:) = %version
Provides: mvn(io.freefair.aspectj:io.freefair.aspectj.gradle.plugin:pom:) = %version
Provides: mvn(io.freefair.aspectj.base:io.freefair.aspectj.base.gradle.plugin:pom:) = %version
Provides: mvn(io.freefair.aspectj.post-compile-weaving:io.freefair.aspectj.post-compile-weaving.gradle.plugin:pom:) = %version

%description
FreeFair AspectJ Gradle plugins with the io.freefair.aspectj,
io.freefair.aspectj.base and io.freefair.aspectj.post-compile-weaving plugin markers.

%prep
%setup -q -n %name-%version
%autopatch -p1

%build
JAVA_HOME=%_jvmdir/java-21-openjdk \
    GITHUB_ACTIONS=true GITHUB_SHA=%upstream_commit \
    %gradle_publish -Dmaven.repo.local=%{_mavenrepolocal}/repository

%install
%gradle_register --artifacts=plugin-utils-
%gradle_install
install -d %buildroot%_javadir %buildroot%_mavenpomdir
%gradle_install_plugin --artifacts=aspectj-plugin-,io.freefair.aspectj.gradle.plugin-,io.freefair.aspectj.base.gradle.plugin-,io.freefair.aspectj.post-compile-weaving.gradle.plugin-

%check
JAVA_HOME=%_jvmdir/java-21-openjdk \
    GITHUB_ACTIONS=true GITHUB_SHA=%upstream_commit \
    %gradle_check -Dmaven.repo.local=%{_mavenrepolocal}/repository

%files -f .mfiles
%doc LICENSE
%_javadir/%name/aspectj-plugin.jar
%_mavenpomdir/%name/aspectj-plugin.pom
%_mavenpomdir/%name/io.freefair.aspectj.gradle.plugin.pom
%_mavenpomdir/%name/io.freefair.aspectj.base.gradle.plugin.pom
%_mavenpomdir/%name/io.freefair.aspectj.post-compile-weaving.gradle.plugin.pom

%changelog
* Thu Oct 29 2026 Ivan Khanas <xeno@altlinux.org> 8.13.1-alt1
- Initial package for ALT Linux.
