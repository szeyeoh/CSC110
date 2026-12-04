from __future__ import annotations

import datetime

from entities import Order
from food_delivery_system import FoodDeliverySystem
import random

class Event:
    """An abstract class representing an event in a food delivery simulation.

    Instance Attributes:
        - timestamp: the start time of the event
    """
    timestamp: datetime.datetime

    def __init__(self, timestamp: datetime.datetime) -> None:
        """Initialize this event with the given timestamp."""
        self.timestamp = timestamp

    def handle_event(self, system: FoodDeliverySystem) -> None:
        """Mutate the given food delivery system to process this event.
        """
        raise NotImplementedError


class NewOrderEvent(Event):
    """An event representing when a customer places an order at a vendor."""
    # Private Instance Attributes:
    #   _order: the new order to be added to the FoodDeliverySystem
    _order: Order

    def __init__(self, order: Order) -> None:
        """Initialize a NewOrderEvent for the given order."""
        Event.__init__(self, order.start_time)
        self._order = order

    def handle_event(self, system: FoodDeliverySystem) -> list[Event]:
        """Mutate system by placing an order.
        """
        if system.place_order(self._order):
            return [CompleteOrderEvent(self._order, self.timestamp + datetime.timedelta(minutes = 10))]
        else:
            return []

class CompleteOrderEvent(Event):
    """An event represeting when a courier has completed a delivery to a customer."""
    # Private Instance Attribute
    #  _order: the new order to be added to the FoodDeliverySystem
    _order: Order

    def __init__(self,  order: Order, timestamp: datetime.datetime,) -> None:
        """Initialize a NewOrderEvent for the given order."""
        Event.__init__(self, order.start_time)
        self._order = order

    def handle_event(self, system: FoodDeliverySystem) -> list[Event]:
        """Mutate system by completing an order.
        """
        system.complete_order(self._order, self.timestamp)
        return []   



class GenerateOrdersEvent(Event):
    """An event that causes a random generation of new orders.

    Representation Invariants:
    - self._duration > 0
    """
    # Private Instance Attributes:
    #   - _duration: the number of hours to generate orders for
    _duration: int

    def __init__(self, timestamp: datetime.datetime, duration: int) -> None:
        """Initialize this event with timestamp and the duration in hours.

        Preconditions:
            - duration > 0
        """
        Event.__init__(self, timestamp)
        self._duration = duration

    def handle_event(self, system: FoodDeliverySystem) -> list[Event]:
        """Generate new orders for this event's timestamp and duration."""
        # NOTE: accessing private attributes like system._customers from outside
        # FoodDeliverySystem is bad practice! Instead, we should add helper methods
        # to FoodDeliverySystem (e.g., get_customers and get_vendors) and call those.
        customers = [system._customers[name] for name in system._customers]
        vendors = [system._vendors[name] for name in system._vendors]

        events = []  # Event accumulator

        current_time = self.timestamp
        end_time = self.timestamp + datetime.timedelta(hours=self._duration)

        while current_time <= end_time:
            # Create a randomly-generated Order called new_order
            new_order = Order(random.choice(customers),
                                random.choice(vendors),
                                {},
                                current_time)
            new_order_event = NewOrderEvent(new_order)
            events.append(new_order_event)

            # Update current_time
            current_time = current_time + datetime.timedelta(minutes = float(random.randint(1,60)))

        return events

def run_simulation(initial_events: list[Event], system: FoodDeliverySystem) -> None:
    events = EventQueueList()
    for event in initial_events:
        events.enqueue(event)

    # Repeatedly remove and process the next event
    while not events.is_empty():
        event = events.dequeue()

        new_events = event.handle_event(system)
        for new_event in new_events:
            events.enqueue(new_event)