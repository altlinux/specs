%define _unpackaged_files_terminate_build 1

Name: jetbrains-completion-ranking-java
Version: 0.9.4
Release: alt1

Summary: JetBrains completion ranking data for Java
License: Apache-2.0
Group: Development/Java
URL: https://packages.jetbrains.team/maven/p/ij/intellij-dependencies/org/jetbrains/intellij/deps/completion/completion-ranking-java/

Source: %name-%version.tar

BuildRequires: java-21-openjdk-devel
BuildRequires: javapackages-local

BuildArch: noarch

%description
Pretrained model and feature data for ranking Java code completion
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
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 0.9.4-alt1
- Initial build for ALT.
