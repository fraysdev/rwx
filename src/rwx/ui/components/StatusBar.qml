import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ToolBar {
    id: root
    required property var controller
    position: ToolBar.Footer
    implicitHeight: 32

    RowLayout {
        id: leftStatus
        anchors {
            top: parent.top
            left: parent.left
            bottom: parent.bottom
        }
        spacing: 0

        Label {
            text: Qt.formatDateTime(controller.info.timeCreated, "yy-MM-dd, hh:mm:ss")
            color: "white"
            font.family: "monospace"
            leftPadding: 4
            rightPadding: 4
        }

        Label {
            text: controller.info.formattedSize
            color: "white"
            font.family: "monospace"
            leftPadding: 4
            rightPadding: 4
        }
    }

    RowLayout {
        id: rightStatus
        anchors {
            top: parent.top
            right: parent.right
            bottom: parent.bottom
        }
        spacing: 0

        Label {
            text: controller.encoding.toUpperCase()
            color: "white"
            font.family: "monospace"
            leftPadding: 4
            rightPadding: 4
        }

        Label {
            text: controller.lineBreak
            color: "white"
            font.family: "monospace"
            leftPadding: 4
            rightPadding: 4
        }
    }
}
