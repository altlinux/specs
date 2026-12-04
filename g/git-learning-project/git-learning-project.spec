Name: git-learning-project
Version: 212.0.2
Release: alt1

Summary: Git practice project for IDE Features Trainer
License: Unknown
Group: Development/Tools
URL: https://www.jetbrains.com/help/idea/feature-trainer.html

Source0: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: git
BuildRequires: java-17-openjdk-devel
BuildRequires: maven-local

%description
Project files and Git history used by the Git lessons in JetBrains IDE
Features Trainer.

%prep
%setup

%build
cp -a data fixture
mv fixture/learnProjects/GitProject/{git-metadata,.git}
jar --create --no-manifest --file git-learning-project.jar -C fixture .

%install
%mvn_artifact pom.xml git-learning-project.jar
%mvn_install

%check
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_NO_LAZY_FETCH=1
git -c core.hooksPath=/dev/null --git-dir=fixture/learnProjects/GitProject/.git \
    fsck --full --no-reflogs --no-dangling

%files -f .mfiles

%changelog
* Wed Dec 02 2026 Ivan Khanas <xeno@altlinux.org> 212.0.2-alt1
- Initial build for ALT.
