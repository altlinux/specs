Name: terminal-completion-db
Version: 0.7.0
Release: alt1

Summary: Shell command completion data for JetBrains terminal
License: Unknown
Group: Development/Java
URL: https://github.com/JetBrains/intellij-community/tree/master/plugins/terminal

Source0: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-17-openjdk-devel
BuildRequires: maven-local

%description
Shell command specifications and the resource registry for the JetBrains
terminal completion engine.

%prep
%setup

%build
jar --create --no-manifest --file completion-db-with-extensions.jar -C data .

%install
%mvn_artifact pom.xml completion-db-with-extensions.jar
%mvn_install

%files -f .mfiles

%changelog
* Wed Dec 02 2026 Ivan Khanas <xeno@altlinux.org> 0.7.0-alt1
- Initial build for ALT.
