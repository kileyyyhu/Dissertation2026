<<<<<<< HEAD
# Optimization Train Routes Planning Using Real-Time Train and Weather Data - Dissertation2026 - Yingtong Hu 6845068


=======
# Optimization Train Routes Planning Using Train and Real-Time Weather Data - Dissertation2026 - Yingtong Hu 6845068
>>>>>>> backend

## Getting started

To make it easy for you to get started with GitLab, here's a list of recommended next steps.

Already a pro? Just edit this README.md and make it your own. Want to make it easy? [Use the template at the bottom](#editing-this-readme)!

## Add your files

- [Create](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#create-a-file) or [upload](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#upload-a-file) files
- [Add files using the command line](https://docs.gitlab.com/topics/git/add_files/#add-files-to-a-git-repository) or push an existing Git repository with the following command:

```
cd existing_repo
git remote add origin https://gitlab.surrey.ac.uk/yh01287/dissertation2026.git
git branch -M main
git push -uf origin main
```

## Integrate with your tools

- [Set up project integrations](https://gitlab.surrey.ac.uk/yh01287/dissertation2026/-/settings/integrations)

## Collaborate with your team

- [Invite team members and collaborators](https://docs.gitlab.com/ee/user/project/members/)
- [Create a new merge request](https://docs.gitlab.com/ee/user/project/merge_requests/creating_merge_requests.html)
- [Automatically close issues from merge requests](https://docs.gitlab.com/ee/user/project/issues/managing_issues.html#closing-issues-automatically)
- [Enable merge request approvals](https://docs.gitlab.com/ee/user/project/merge_requests/approvals/)
- [Set auto-merge](https://docs.gitlab.com/user/project/merge_requests/auto_merge/)

## Test and Deploy

Use the built-in continuous integration in GitLab.

- [Get started with GitLab CI/CD](https://docs.gitlab.com/ee/ci/quick_start/)
- [Analyze your code for known vulnerabilities with Static Application Security Testing (SAST)](https://docs.gitlab.com/ee/user/application_security/sast/)
- [Deploy to Kubernetes, Amazon EC2, or Amazon ECS using Auto Deploy](https://docs.gitlab.com/ee/topics/autodevops/requirements.html)
- [Use pull-based deployments for improved Kubernetes management](https://docs.gitlab.com/ee/user/clusters/agent/)
- [Set up protected environments](https://docs.gitlab.com/ee/ci/environments/protected_environments.html)

---

# Editing this README

When you're ready to make this README your own, just edit this file and use the handy template below (or feel free to structure it however you want - this is just a starting point!). Thanks to [makeareadme.com](https://www.makeareadme.com/) for this template.

## Suggestions for a good README

Every project is different, so consider which of these sections apply to yours. The sections used in the template are suggestions for most open source projects. Also keep in mind that while a README can be too long and detailed, too long is better than too short. If you think your README is too long, consider utilizing another form of documentation rather than cutting out information.

## Name
<<<<<<< HEAD
# Optimization Train Routes Planning Using Real-Time Train and Weather Data - Dissertation2026 - Yingtong Hu 6845068

## Description
This project provides a commuting web application that allows users to check train availability and the reliability of catching the train during daily travel. Data provided by two API via National Rail and Met Office with their train and weather forecast information. Optimizing route result will display estimated level of delay risk based on weather condition.
=======

# Optimization Train Routes Planning Using Train and Real-Time Weather Data - Dissertation2026 - Yingtong Hu 6845068

## Description

This project provides a commuting web application that allows users to check train route in two scenarios specifically.
Scenario 1 - Guildford to Ascot
Scenario 2 - Southampton to Ascot

- List of related stations is shown below:

Scenario 1 (stations)
Wokingham - WKM
Ascot - ACT
Virginia Water - VIR
Waterloo - WAT
Woking - WOK
Guildford - GLD
Aldershot - AHT

Scenario 2 (stations)
Reading - RDG
Ascot - ACT
Waterloo - WAT
Clapham Junction - CLJ
Woking - WOK
Ash Vale - AHV
Southamption - SOU

Detailed edge costs are provided in dissertation report

Data provided by API via Met Office with it weather forecast information. Datasets for train station CRS and geographical lat/lon data. Optimizing route result will display estimated level of delay risk based on weather condition, with level of weather impact risk as well.

Optimize route algorithm for this project is the A\* search, using with heuristic for efficient search. Weather penalty is also taken into consideration, there are two kinds of route: 1. the fastest (normal) route 2. the weather impact route that also count weather risk level into the edge cost.

There has a search component for user to enter start station, end station and scenario network graph for selection. It will render the fastest route by default in a new page, and alternative route that consider weather impact can be selected later. The optimize route result page is display three components, a search component, a weather info component that show weather data from all passing stations, and a result component that show the train route.
>>>>>>> backend

Let people know what your project can do specifically. Provide context and add a link to any reference visitors might be unfamiliar with. A list of Features or a Background subsection can also be added here. If there are alternatives to your project, this is a good place to list differentiating factors.

## Badges

On some READMEs, you may see small images that convey metadata, such as whether or not all the tests are passing for the project. You can use Shields to add some to your README. Many services also have instructions for adding a badge.

## Visuals

Depending on what you are making, it can be a good idea to include screenshots or even a video (you'll frequently see GIFs rather than actual videos). Tools like ttygif can help, but check out Asciinema for a more sophisticated method.

## Installation

Within a particular ecosystem, there may be a common way of installing things, such as using Yarn, NuGet, or Homebrew. However, consider the possibility that whoever is reading your README is a novice and would like more guidance. Listing specific steps helps remove ambiguity and gets people to using your project as quickly as possible. If it only runs in a specific context like a particular programming language version or operating system or has dependencies that have to be installed manually, also add a Requirements subsection.

## Usage
<<<<<<< HEAD
=======

>>>>>>> backend
This project was developed for academic purposes as part of Yingtong Hu's University of Surrey dissertation.
Use examples liberally, and show the expected output if you can. It's helpful to have inline the smallest example of usage that you can demonstrate, while providing links to more sophisticated examples if they are too long to reasonably include in the README.

## Support

Tell people where they can go to for help. It can be any combination of an issue tracker, a chat room, an email address, etc.

## Roadmap

If you have ideas for releases in the future, it is a good idea to list them in the README.

## Contributing

State if you are open to contributions and what your requirements are for accepting them.

For people who want to make changes to your project, it's helpful to have some documentation on how to get started. Perhaps there is a script that they should run or some environment variables that they need to set. Make these steps explicit. These instructions could also be useful to your future self.

You can also document commands to lint the code or run tests. These steps help to ensure high code quality and reduce the likelihood that the changes inadvertently break something. Having instructions for running tests is especially helpful if it requires external setup, such as starting a Selenium server for testing in a browser.

## Authors and acknowledgment

Yingtong Hu contributed to this project

## License

For open source projects, say how it is licensed.

## Data source
<<<<<<< HEAD
This project uses National Rail and Met Office data. Contains public sector information licensed under the Open Government Licence v3.0.
=======

This project uses National Rail and Met Office data. Contains public sector information licensed under the Open Government Licence v3.0. CORPUSExtractStationCRS json file contain all CRS code from rail station, NaPTAN csv file contain all lat/lon location data from rail station.
>>>>>>> backend

## Project status

Search component is completed, available to search stations with the correct name for efficient route. Current search function is not support reminder search, error occurred if miss type words.

Weather info component is completed, weather information for each passing stations via route are display in the result page, with temperature, and weather condition.

Optimize route component is half completed, fastest (normal) route path is available but the alternative route that consider the weather risk is not display correctly. Implementation is done but the weather cost might not be large enough to changing the original route, or perhaps the number of stations in rail network graph file (rail_network.json) are too small. The edge cost still take large impact on selecting route.

Normal route and weather impact route are display correctly on optimize route component. It contains two messages: 1. level of train delay (Low/Med/High) based on the weather impact(Low/Med/High)

    2. level of weather condition (Low/Med/High)
