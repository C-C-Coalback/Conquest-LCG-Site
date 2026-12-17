async def rapid_evolution(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if card.get_card_type() == "Army":
        if self.action_object.misc_counter[0] < 2:
            self.action_object.misc_counter[0] = self.action_object.misc_counter[0] + 1
            primary_player.discard_card_from_hand(hand_pos)
            self.action_object.action_chosen = "Rapid Evolution Termagant"
            await self.send_update_message("Please choose a planet to place a Termagant")
    elif card.get_card_type() == "Attachment":
        if self.action_object.misc_counter[1] < 2:
            self.action_object.misc_counter[1] = self.action_object.misc_counter[1] + 1
            primary_player.discard_card_from_hand(hand_pos)
            primary_player.draw_card()
    elif card.get_card_type() == "Support":
        if self.action_object.misc_counter[2] < 2:
            self.action_object.misc_counter[2] = self.action_object.misc_counter[2] + 1
            primary_player.discard_card_from_hand(hand_pos)
            primary_player.add_resources(1)
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Rapid Evolution cannot discard Events.")
