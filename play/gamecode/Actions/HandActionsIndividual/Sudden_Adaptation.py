async def sudden_adaptation(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if self.action_object.chosen_first_card:
        card = primary_player.get_card_in_hand(int(game_update_string[2]))
        if card is None:
            return None
        if card.get_cost() <= self.action_object.misc_counter:
            if card.get_card_type() == "Army":
                if card.get_faction() == "Tyranids":
                    if self.misc_target_choice != card.get_name():
                        primary_player.add_card_to_planet(card, self.action_object.misc_target_planet)
                        primary_player.remove_card_from_hand(int(game_update_string[2]))
                        primary_player.resolve_played_any_event()
                        self.action_cleanup()
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          "The name of the new card must be different to the returned card.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Card is not a Tyranids unit.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an army unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Cost of the card is greater than the cost of the unit returned.")

