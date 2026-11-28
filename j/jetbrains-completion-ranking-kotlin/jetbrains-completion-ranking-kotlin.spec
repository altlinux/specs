%define _unpackaged_files_terminate_build 1

Name: jetbrains-completion-ranking-kotlin
Version: 0.4.3
Release: alt1

Summary: JetBrains completion ranking data for Kotlin
License: Apache-2.0
Group: Development/Java
URL: https://packages.jetbrains.team/maven/p/ij/intellij-dependencies/org/jetbrains/intellij/deps/completion/completion-ranking-kotlin/

Source: %name-%version.tar

BuildRequires: java-21-openjdk-devel
BuildRequires: javapackages-local

BuildArch: noarch

%description
Pretrained model and feature data for ranking Kotlin code completion
suggestions in JetBrains IDEs.

%prep
%setup

%build
jar --create --no-manifest --file %name.jar -C resources .

%install
%mvn_artifact pom.xml %name.jar
%mvn_install

%files -f .mfiles
%doc LICENSE

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 0.4.3-alt1
- Initial build for ALT.
