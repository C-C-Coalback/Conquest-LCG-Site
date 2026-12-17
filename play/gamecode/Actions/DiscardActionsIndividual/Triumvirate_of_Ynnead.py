async def triumvirate_of_ynnead(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard):
    if not self.action_object.chosen_first_card:
        if chosen_discard == int(primary_player.number):
            card = self.preloaded_find_card(primary_player.discard[pos_discard])
            if self.trium_tracker[0] != card.get_name():
                if not card.check_for_a_trait("Elite"):
                    if card.get_card_type() == "Army":
                        self.card_to_deploy = card
                        self.action_object.chosen_first_card = True
                        primary_player.aiming_reticle_coords_discard = pos_discard
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          "Card is not a unit.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "Elite units cannot be deployed with Triumvirate of Ynnead.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Triumvirate of Ynnead must deploy cards of different names.")
