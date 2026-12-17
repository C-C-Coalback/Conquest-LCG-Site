async def bolster_the_defense(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    card = primary_player.get_card_in_hand(int(game_update_string[2]))
    if card is None:
        return None
    if card.get_card_type() == "Support":
        if card.get_cost() <= self.action_object.misc_counter:
            primary_player.add_to_hq(card)
            primary_player.remove_card_from_hand(int(game_update_string[2]))
            primary_player.resolve_played_any_event()
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Cost of the card is too great.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not a Support.")
