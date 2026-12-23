from django.shortcuts import render
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

from rest_framework.views import APIView
from rest_framework.response import Response

from .models import ShippingLabel
from .serializers import ShippingLabelSerializer
from .opencart import get_order


def home(request):
    return render(request, "labels/index.html")


@method_decorator(csrf_exempt, name="dispatch")
class ShippingLabelListView(APIView):

    authentication_classes = []
    permission_classes = []

    def get(self, request):
        labels = ShippingLabel.objects.all()
        serializer = ShippingLabelSerializer(labels, many=True)
        return Response(serializer.data)

    def post(self, request):

        orders = request.data.get("orders", [])

        if not orders:
            return Response(
                {"error": "At least one order is required."},
                status=400
            )

        if len(orders) > 6:
            return Response(
                {"error": "Maximum 6 orders can be generated at once."},
                status=400
            )

        labels_to_create = []
        errors = []

        # First fetch and validate all orders
        for item in orders:

            order_number = str(item.get("order_number", "")).strip()
            awb_number = str(item.get("awb_number", "")).strip()

            if not order_number:
                errors.append("Order number is missing.")
                continue

            if not awb_number:
                errors.append(f"AWB is missing for order {order_number}.")
                continue

            order = get_order(order_number)

            if not order:
                errors.append(
                    f"Order {order_number} was not found in OpenCart."
                )
                continue

            address_parts = []

            if order["shipping_company"]:
                address_parts.append(order["shipping_company"])

            if order["shipping_address_1"]:
                address_parts.append(order["shipping_address_1"])

            if order["shipping_address_2"]:
                address_parts.append(order["shipping_address_2"])

            address = "\n".join(address_parts)

            customer_name = (
                f'{order["shipping_firstname"]} '
                f'{order["shipping_lastname"]}'
            ).strip()

            labels_to_create.append({
                "order_number": order_number,
                "awb_number": awb_number,
                "customer_name": customer_name,
                "address": address,
                "city": order["shipping_city"],
                "postcode": order["shipping_postcode"],
                "state": order["shipping_zone"],
                "country": order["shipping_country"],
                "email": order["email"],
                "phone": order["telephone"],
            })

        # If any order failed, don't create partial labels
        if errors:
            return Response(
                {"errors": errors},
                status=400
            )

        # Create all labels
        created_labels = []

        for label_data in labels_to_create:
            label = ShippingLabel.objects.create(**label_data)
            created_labels.append(label)

        serializer = ShippingLabelSerializer(
            created_labels,
            many=True
        )

        return Response(
            {
                "message": f"{len(created_labels)} labels created successfully.",
                "labels": serializer.data
            },
            status=201
        )


class ShippingLabelDetailView(APIView):

    authentication_classes = []
    permission_classes = []

    def get(self, request, pk):

        try:
            label = ShippingLabel.objects.get(pk=pk)

        except ShippingLabel.DoesNotExist:

            return Response(
                {"error": "Shipping label not found"},
                status=404
            )

        serializer = ShippingLabelSerializer(label)

        return Response(serializer.data)