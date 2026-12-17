async def kwik_konstruckshun(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    card = primary_player.get_card_in_hand(hand_pos)
    if card is None:
        return None
    if card.get_card_type() == "Support":
        if card.get_cost() < 4:
            if primary_player.add_to_hq(card):
                primary_player.remove_card_from_hand(hand_pos)
                last_el_index = len(primary_player.headquarters) - 1
                primary_player.headquarters[last_el_index].quick_construct = True
                primary_player.resolve_played_any_event()
                self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Cost of the card is too great.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not a Support.")
