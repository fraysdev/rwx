import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ToolBar {
    id: root
    required property var model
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
            text: Qt.formatDateTime(model.info.timeCreated, "yy-MM-dd, hh:mm:ss")
            color: "white"
            leftPadding: 4
            rightPadding: 4
        }

        Label {
            text: model.info.formattedSize
            color: "white"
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
            text: model.encoding.toUpperCase()
            color: "white"
            leftPadding: 4
            rightPadding: 4
        }

        Label {
            text: model.lineBreak
            color: "white"
            leftPadding: 4
            rightPadding: 4
        }
    }
}
