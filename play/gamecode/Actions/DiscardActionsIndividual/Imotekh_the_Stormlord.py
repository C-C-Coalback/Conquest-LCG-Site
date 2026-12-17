async def imotekh_the_stormlord(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard):
    if not self.action_object.chosen_first_card:
        if chosen_discard == int(primary_player.number):
            card = self.preloaded_find_card(primary_player.discard[pos_discard])
            if card.get_card_type() != "Event":
                if not card.get_unique():
                    if not card.check_for_a_trait("Elite"):
                        self.action_object.misc_target_player = card.get_ability()
                        self.action_object.misc_misc = card.get_card_type()
                        self.action_object.chosen_first_card = True
                        primary_player.remove_card_from_game(card.get_name())
                        del primary_player.discard[pos_discard]
                        await self.send_update_message("Granting the " + card.get_ability() + "'s text box.")
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          "Imotekh the Stormlord cannot swap Elite cards.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Imotekh the Stormlord cannot swap Unique cards.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Imotekh the Stormlord cannot swap the textboxes of Event cards.")
