import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Effects

ApplicationWindow {
    id: window
    width: 1440
    height: 900
    minimumWidth: 1100
    minimumHeight: 700
    visible: true
    title: "AAA OS"
    color: "#07101f"

    property string currentPage: "Home"
    property string assistantText: ""
    property string lastReply: "AAA Assistant is ready. Try: system status"

    Connections {
        target: aaa
        function onReplyReady(value) {
            window.lastReply = value
            replyText.text = value
        }
    }

    Rectangle {
        anchors.fill: parent
        gradient: Gradient {
            GradientStop { position: 0.0; color: "#081329" }
            GradientStop { position: 0.55; color: "#0a1630" }
            GradientStop { position: 1.0; color: "#10112b" }
        }
    }

    RowLayout {
        anchors.fill: parent
        spacing: 0

        Rectangle {
            Layout.preferredWidth: 205
            Layout.fillHeight: true
            color: "#0a1428"
            border.color: "#1c3152"

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: 16
                spacing: 12

                RowLayout {
                    Layout.fillWidth: true
                    spacing: 10
                    Rectangle {
                        width: 38; height: 38; radius: 12
                        color: "#1766d8"
                        Text { anchors.centerIn: parent; text: "A"; color: "white"; font.pixelSize: 25; font.bold: true }
                    }
                    Column {
                        Text { text: "AAA OS"; color: "#f3f7ff"; font.pixelSize: 18; font.bold: true }
                        Text { text: "Agentic desktop"; color: "#8da6c9"; font.pixelSize: 10 }
                    }
                }
                Rectangle { Layout.fillWidth: true; height: 1; color: "#223756" }
                Repeater {
                    model: ["Home", "AI Assistant", "Agent Workspace", "Automation", "Files", "System Monitor", "Settings"]
                    delegate: Button {
                        Layout.fillWidth: true
                        height: 44
                        text: modelData
                        highlighted: window.currentPage === modelData
                        onClicked: window.currentPage = modelData
                        background: Rectangle {
                            radius: 10
                            color: highlighted ? "#174a91" : (parent.hovered ? "#142642" : "transparent")
                            border.color: highlighted ? "#3389ff" : "transparent"
                        }
                        contentItem: Text {
                            text: parent.text
                            color: "#e5efff"
                            font.pixelSize: 13
                            verticalAlignment: Text.AlignVCenter
                            leftPadding: 12
                        }
                    }
                }
                Item { Layout.fillHeight: true }
                Rectangle {
                    Layout.fillWidth: true
                    height: 82
                    radius: 12
                    color: "#101f3a"
                    border.color: "#28466d"
                    Column {
                        anchors.centerIn: parent
                        spacing: 5
                        Text { anchors.horizontalCenter: parent.horizontalCenter; text: "AAA OS"; color: "#e9f3ff"; font.bold: true }
                        Text { anchors.horizontalCenter: parent.horizontalCenter; text: "Local-first • Permissioned"; color: "#91a9c8"; font.pixelSize: 10 }
                    }
                }
            }
        }

        ColumnLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            Layout.margins: 18
            spacing: 16

            RowLayout {
                Layout.fillWidth: true
                Text { text: window.currentPage; color: "#f4f7ff"; font.pixelSize: 26; font.bold: true }
                Item { Layout.fillWidth: true }
                Label { text: "●  LOCAL SYSTEM"; color: "#4ee0a2"; font.pixelSize: 11; font.bold: true }
                Label { text: Qt.formatDateTime(new Date(), "ddd dd MMM  hh:mm"); color: "#8ea4c4" }
            }

            StackLayout {
                Layout.fillWidth: true
                Layout.fillHeight: true
                currentIndex: ["Home", "AI Assistant", "Agent Workspace", "Automation", "Files", "System Monitor", "Settings"].indexOf(window.currentPage)

                // Home
                Flickable {
                    contentHeight: homeColumn.implicitHeight
                    clip: true
                    ColumnLayout {
                        id: homeColumn
                        width: parent.width
                        spacing: 16
                        RowLayout {
                            Layout.fillWidth: true
                            Rectangle {
                                Layout.fillWidth: true
                                Layout.preferredHeight: 112
                                radius: 18
                                color: "#102548"
                                border.color: "#24558c"
                                Column {
                                    anchors.left: parent.left; anchors.leftMargin: 22
                                    anchors.verticalCenter: parent.verticalCenter
                                    spacing: 8
                                    Text { text: "Welcome to AAA OS"; color: "white"; font.pixelSize: 25; font.bold: true }
                                    Text { text: "A Linux desktop with a permissioned agent runtime"; color: "#9db7d9"; font.pixelSize: 13 }
                                }
                            }
                        }
                        GridLayout {
                            Layout.fillWidth: true
                            columns: 3
                            rowSpacing: 12
                            columnSpacing: 12
                            Repeater {
                                model: [
                                    {label: "CPU usage", value: aaa.cpuUsage, suffix: "%"},
                                    {label: "Memory usage", value: aaa.memoryUsage, suffix: "%"},
                                    {label: "Disk usage", value: aaa.diskUsage, suffix: "%"}
                                ]
                                delegate: Rectangle {
                                    Layout.fillWidth: true
                                    Layout.preferredHeight: 105
                                    radius: 14
                                    color: "#101f3a"
                                    border.color: "#25446d"
                                    Column {
                                        anchors.left: parent.left; anchors.leftMargin: 16
                                        anchors.verticalCenter: parent.verticalCenter
                                        spacing: 9
                                        Text { text: modelData.label; color: "#9bb2d2"; font.pixelSize: 12 }
                                        Text { text: modelData.value + modelData.suffix; color: "#f3f7ff"; font.pixelSize: 26; font.bold: true }
                                    }
                                }
                            }
                        }
                        Rectangle {
                            Layout.fillWidth: true
                            Layout.preferredHeight: 230
                            radius: 16
                            color: "#101f3a"
                            border.color: "#285080"
                            ColumnLayout {
                                anchors.fill: parent
                                anchors.margins: 20
                                spacing: 12
                                Text { text: "AI Command Center"; color: "#f4f7ff"; font.pixelSize: 21; font.bold: true }
                                Text { text: "Ask the current AAA OS runtime to perform a supported task."; color: "#9bb2d2"; font.pixelSize: 12 }
                                RowLayout {
                                    Layout.fillWidth: true
                                    TextField {
                                        id: homePrompt
                                        Layout.fillWidth: true
                                        placeholderText: "Try: system status"
                                        onAccepted: { aaa.ask(text); text = "" }
                                    }
                                    Button { text: "Run"; onClicked: { aaa.ask(homePrompt.text); homePrompt.text = "" } }
                                }
                                Text { text: "Supported now: read-only system status. Other requests are safely rejected."; color: "#70d6b0"; font.pixelSize: 11 }
                            }
                        }
                        RowLayout {
                            Layout.fillWidth: true
                            spacing: 12
                            InfoPanel { Layout.fillWidth: true; heading: "Agent runtime"; body: "System assistant\nExplicit tool allow-list\nWorkflow state tracking" }
                            InfoPanel { Layout.fillWidth: true; heading: "Host"; body: aaa.osName + "\n" + aaa.architecture + "\nLive resource sampling" }
                        }
                    }
                }

                // Assistant
                ColumnLayout {
                    spacing: 12
                    Rectangle {
                        Layout.fillWidth: true
                        Layout.fillHeight: true
                        radius: 16; color: "#101f3a"; border.color: "#25446d"
                        ColumnLayout {
                            anchors.fill: parent; anchors.margins: 18
                            Text { text: "AAA Assistant"; color: "white"; font.pixelSize: 22; font.bold: true }
                            Text { text: "Connected to the local Python automation runtime"; color: "#8fa9cb"; font.pixelSize: 12 }
                            ScrollView {
                                Layout.fillWidth: true; Layout.fillHeight: true
                                TextArea {
                                    id: replyText
                                    readOnly: true
                                    wrapMode: TextEdit.Wrap
                                    text: window.lastReply
                                    color: "#dce9ff"
                                    background: Rectangle { color: "#0a1428"; radius: 10 }
                                }
                            }
                            RowLayout {
                                Layout.fillWidth: true
                                TextField {
                                    id: assistantPrompt
                                    Layout.fillWidth: true
                                    placeholderText: "Enter a request..."
                                    onAccepted: { aaa.ask(text); text = "" }
                                }
                                Button { text: "Send"; onClicked: { aaa.ask(assistantPrompt.text); assistantPrompt.text = "" } }
                            }
                        }
                    }
                }

                // Agent workspace
                ColumnLayout {
                    spacing: 12
                    Text { text: "Registered specialist agents"; color: "white"; font.pixelSize: 21; font.bold: true }
                    Rectangle {
                        Layout.fillWidth: true; Layout.fillHeight: true
                        radius: 14; color: "#101f3a"; border.color: "#25446d"
                        Column {
                            anchors.fill: parent; anchors.margins: 18; spacing: 14
                            AgentRow { title: "System Assistant"; detail: "Available • Read-only system status workflow"; active: true }
                            AgentRow { title: "Research Agent"; detail: "Planned • Not implemented"; active: false }
                            AgentRow { title: "File Agent"; detail: "Planned • Not implemented"; active: false }
                            AgentRow { title: "Developer Agent"; detail: "Planned • Not implemented"; active: false }
                            AgentRow { title: "Automation Agent"; detail: "Planned • Not implemented"; active: false }
                            AgentRow { title: "Security Agent"; detail: "Planned • Not implemented"; active: false }
                        }
                    }
                }

                // Automation
                ColumnLayout {
                    spacing: 12
                    Text { text: "Automation workflows"; color: "white"; font.pixelSize: 21; font.bold: true }
                    Rectangle {
                        Layout.fillWidth: true; Layout.preferredHeight: 190
                        radius: 14; color: "#101f3a"; border.color: "#25446d"
                        Column {
                            anchors.fill: parent; anchors.margins: 18; spacing: 12
                            Text { text: "System status workflow"; color: "white"; font.pixelSize: 17; font.bold: true }
                            Text { text: "Request → system assistant → validated task → system.status tool → JSON result"; color: "#9bb2d2"; wrapMode: Text.Wrap; width: parent.width }
                            Button { text: "Run workflow"; onClicked: aaa.ask("system status") }
                            Label { text: "Only the registered read-only tool can execute in this build."; color: "#70d6b0"; font.pixelSize: 11 }
                        }
                    }
                }

                // Files placeholder
                InfoPage { heading: "Files"; detail: "File browsing is not connected yet. The desktop does not read, move, or modify your files in this build." }
                // Monitor
                ColumnLayout {
                    spacing: 14
                    Text { text: "System Monitor"; color: "white"; font.pixelSize: 22; font.bold: true }
                    InfoPanel { Layout.fillWidth: true; heading: "CPU"; body: aaa.cpuUsage + "% current utilization" }
                    InfoPanel { Layout.fillWidth: true; heading: "Memory"; body: aaa.memoryUsage + "% used (Linux /proc/meminfo)" }
                    InfoPanel { Layout.fillWidth: true; heading: "Root filesystem"; body: aaa.diskUsage + "% used" }
                    Button { text: "Refresh metrics"; onClicked: aaa.refresh() }
                }
                // Settings
                InfoPage { heading: "Settings"; detail: "Security defaults: local process, no arbitrary shell, no sudo, no file-write tools, and unsupported requests do not execute." }
            }
        }
    }

    component InfoPanel: Rectangle {
        property string heading: ""
        property string body: ""
        Layout.preferredHeight: 125
        radius: 14
        color: "#101f3a"
        border.color: "#25446d"
        Column {
            anchors.left: parent.left; anchors.top: parent.top; anchors.margins: 16
            spacing: 10
            Text { text: parent.parent.heading; color: "#f0f5ff"; font.bold: true; font.pixelSize: 15 }
            Text { text: parent.parent.body; color: "#9db4d5"; font.pixelSize: 12; lineHeight: 1.35 }
        }
    }
    component AgentRow: RowLayout {
        property string title: ""
        property string detail: ""
        property bool active: false
        Rectangle { width: 10; height: 10; radius: 5; color: active ? "#43d6a0" : "#6d7c96" }
        ColumnLayout {
            Layout.fillWidth: true
            Text { text: title; color: "#edf4ff"; font.pixelSize: 14; font.bold: true }
            Text { text: detail; color: "#91a9ca"; font.pixelSize: 11 }
        }
    }
    component InfoPage: Rectangle {
        property string heading: ""
        property string detail: ""
        radius: 14; color: "#101f3a"; border.color: "#25446d"
        Column {
            anchors.centerIn: parent; width: parent.width * 0.8; spacing: 14
            Text { text: parent.parent.heading; color: "white"; font.pixelSize: 23; font.bold: true }
            Text { text: parent.parent.detail; color: "#9db2d2"; font.pixelSize: 14; wrapMode: Text.Wrap; width: parent.width }
        }
    }
}
