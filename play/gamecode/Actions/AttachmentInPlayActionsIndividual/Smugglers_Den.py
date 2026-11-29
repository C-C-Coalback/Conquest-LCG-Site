async def smugglers_den(self, name, game_update_string, primary_player, secondary_player, player_owning_card, other_player, card_chosen, planet_pos, unit_pos, attachment_pos):
    if card_chosen.name_owner == primary_player.get_name_player():
        if not player_owning_card.get_card_given_pos(planet_pos, unit_pos).attachments[attachment_pos].check_for_a_trait("Drone"):
            primary_player.add_resources(player_owning_card.get_card_given_pos(planet_pos, unit_pos).attachments[attachment_pos].get_cost())
            primary_player.cards.append(player_owning_card.get_card_given_pos(planet_pos, unit_pos).attachments[attachment_pos].get_name())
            del player_owning_card.get_card_given_pos(planet_pos, unit_pos).attachments[attachment_pos]
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Attachment is a Drone.")
