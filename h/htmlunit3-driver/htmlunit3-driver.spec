Name: htmlunit3-driver
Version: 4.41.0
Release: alt1

Summary: Selenium WebDriver implementation for HtmlUnit
License: Apache-2.0
Group: Development/Java
URL: https://github.com/SeleniumHQ/htmlunit-driver
VCS: https://github.com/SeleniumHQ/htmlunit-driver.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Run-HtmlUnitDriver-tests-with-Jetty-12.patch
Patch1: 0002-Build-with-system-Selenium-without-Chromium-tests.patch
Patch2: 0003-Run-the-WebDriver-tests-without-external-network-ac.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: fonts-ttf-dejavu
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: xvfb-run
BuildRequires: mvn(com.tngtech.archunit:archunit-junit4)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires: mvn(org.eclipse.jetty.ee11:jetty-ee11-webapp)
BuildRequires: mvn(org.eclipse.jetty.ee11.websocket:jetty-ee11-websocket-jetty-server)
BuildRequires: mvn(org.htmlunit:htmlunit)
BuildRequires: mvn(org.seleniumhq.selenium:selenium-api)
BuildRequires: mvn(org.seleniumhq.selenium:selenium-firefox-driver)
BuildRequires: mvn(org.seleniumhq.selenium:selenium-support)

%description
WebDriver implementation that uses the HtmlUnit headless browser to run
Selenium tests without starting an external browser process.

%prep
%setup
%autopatch -p1
%pom_remove_dep :selenium-chrome-driver
%pom_remove_dep 'org.seleniumhq.selenium:${selenium.devtools.artifactId}'
%pom_remove_dep :selenium-edge-driver
%pom_xpath_remove pom:project/pom:properties/pom:selenium.devtools.artifactId
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :spotbugs-maven-plugin

%build
xvfb-run -a %mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 4.41.0-alt1
- Initial build for ALT.
