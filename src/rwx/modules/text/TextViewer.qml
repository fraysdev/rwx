pragma ComponentBehavior: Bound

import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import Rwx.Base

BaseViewer {
    id: root

    StackLayout {
        anchors.fill: parent
        currentIndex: {
            if (root.controller.loading)
                return 0;
            if (root.controller.error)
                return 1;
            return 2;
        }

        Label {
            Layout.alignment: Qt.AlignCenter

            text: `Loading file\n${root.controller.info.path}`
            font: fontMetrics.font
            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
        }

        Label {
            Layout.alignment: Qt.AlignCenter

            text: "Something went wrong"
            font: fontMetrics.font
            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
        }

        ListView {
            model: root.controller.contentLines
            clip: true

            delegate: Label {
                required property string contentLine
                text: contentLine
                font: fontMetrics.font
            }
        }
    }

    // Label {
    //     anchors.fill: parent

    //     text: `QML Fault?`
    //     font: fontMetrics.font
    //     horizontalAlignment: Text.AlignHCenter
    //     verticalAlignment: Text.AlignVCenter
    // }

    FontMetrics {
        id: fontMetrics
        font.family: "monospace"
    }


    Component.onCompleted: {
        root.controller.load();
    }
}
