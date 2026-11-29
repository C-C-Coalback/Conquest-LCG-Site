async def dread_command_barge(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if not self.action_object.chosen_first_card:
        if card.get_faction() != "Necrons":
            primary_player.discard_card_from_hand(int(game_update_string[2]))
            self.action_object.chosen_first_card = True
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a non-Necrons unit.")
