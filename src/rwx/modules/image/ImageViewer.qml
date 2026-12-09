pragma ComponentBehavior: Bound

import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import Rwx.Base

Rectangle {
    id: root

    required property var controller

    readonly property real maxZoom: 32.0
    readonly property real minZoom: 0.05
    property real zoom: 1.0

    property real accumulation: 0
    property real limit: 120

    property Component statusLeft: Component {
        RowLayout {
            spacing: 0

            StatusLabel {
                Layout.fillHeight: true
                text: `${image.implicitWidth}x${image.implicitHeight}`
            }
        }
    }

    property Component statusRight: Component {
        RowLayout {
            spacing: 0

            StatusButton {
                Layout.fillHeight: true
                Layout.preferredWidth: this.height

                text: image.smooth ? "󱓻" : "󰝣"
                font.pointSize: 12
                onClicked: image.smooth = !image.smooth
            }

            StatusButton {
                visible: image.frameCount > 1
                Layout.fillHeight: true
                Layout.preferredWidth: this.height

                backgroundColor: image.paused ? "#7a4654" : "#537251"
                text: image.paused ? "󰐊" : ""
                font.pointSize: 12
                onClicked: image.paused = !image.paused
            }
        }
    }


    color: "transparent"

    Flickable {
        id: imageFlickable
        anchors.fill: parent
        boundsBehavior: Flickable.OvershootBounds
        clip: true

        contentHeight: Math.max(image.height, height)
        contentWidth: Math.max(image.width, width)

        AnimatedImage {
            id: image
            source: root.controller.source
            asynchronous: true
            smooth: implicitWidth > 256 || implicitHeight > 256

            width: implicitWidth * root.zoom
            height: implicitHeight * root.zoom
            x: (imageFlickable.contentWidth - width) / 2
            y: (imageFlickable.contentHeight - height) / 2

            Component.onCompleted: root.fitToFlickable()
        }
    }

    MouseArea {
        anchors.fill: parent
        acceptedButtons: Qt.NoButton
        cursorShape: imageFlickable.dragging ? Qt.ClosedHandCursor : Qt.OpenHandCursor

        onWheel: (event) => {
            // Reversing touchpad scroll if natural scrolling enabled
            root.accumulation += event.inverted ? -event.angleDelta.y : event.angleDelta.y;

            const rotation = Math.trunc(root.accumulation / root.limit);
            if (rotation != 0) {
                root.accumulation -= root.limit * rotation;
                root.zoomAtCenter(root.zoom * Math.pow(1.15, rotation))
            }
        }
    }

    function zoomAtCenter(newZoom) {
        newZoom = Math.max(minZoom, Math.min(maxZoom, newZoom));
        if (newZoom === root.zoom) return;

        const px = imageFlickable.width / 2;
        const py = imageFlickable.height / 2;
        const ix = (imageFlickable.contentX + px - image.x) / root.zoom;
        const iy = (imageFlickable.contentY + py - image.y) / root.zoom;

        root.zoom = newZoom;
        imageFlickable.contentX = image.x + ix * root.zoom - px;
        imageFlickable.contentY = image.y + iy * root.zoom - py;
        imageFlickable.returnToBounds();
    }

    function fitToFlickable() {
        if (image.implicitWidth <= 0 || image.implicitHeight <= 0) return;

        const zoomFit = Math.min(
            imageFlickable.width / image.implicitWidth,
            imageFlickable.height / image.implicitHeight);
        root.zoom = Math.max(minZoom, Math.min(maxZoom, zoomFit));
        imageFlickable.contentX = 0;
        imageFlickable.contentY = 0;
    }
}
